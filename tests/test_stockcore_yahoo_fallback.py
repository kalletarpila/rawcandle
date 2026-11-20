"""Shared real SQLite Yahoo/split path; all histories below are synthetic."""
import sqlite3
from types import SimpleNamespace

import pandas as pd
import pytest

import main
from analysis import splits_price_backfill as spb
from services import stock_update_service as service
from services import stockcore_price_provider as bridge
from tests.test_stockcore_price_provider import data
from tests.test_splits_price_backfill import _make_db


def frame(days):
    return pd.DataFrame(dict(Open=[40.]*len(days),High=[42.]*len(days),Low=[39.]*len(days),
                             Close=[41.]*len(days),Volume=[1000]*len(days)),index=pd.to_datetime(days))


def rows(path):
    with sqlite3.connect(path) as c:
        return c.execute('SELECT * FROM osakedata ORDER BY osake,pvm').fetchall()


@pytest.mark.parametrize('ticker,split', [(t,t in {'ADGM','AIIO','CISS','RETO','INM','SCCO','SOXX','SCNI'})
    for t in ['DEC','SHEL','BEAG','CAPS','HIO','ADGM','AIIO','CISS','RETO','INM','SCCO','SOXX','SCNI']])
def test_missing_and_held_share_real_yahoo_writer_and_split_refresh(data,tmp_path,monkeypatch,ticker,split):
    daily=frame(['2024-01-04']);full=frame(['2024-01-02','2024-01-03','2024-01-04'])
    # Ratios retained in the authorized pilot; price frames stay synthetic.
    ratio={'ADGM':1/30,'AIIO':1/25,'CISS':1/5,'RETO':1/8,'INM':1/10,'SCCO':1.01,'SOXX':3,'SCNI':1/4}.get(ticker)
    results=[]
    for trigger in ['missing','held']:
        db=tmp_path/(trigger+'.db');analysis=tmp_path/'analysis.db'
        with sqlite3.connect(data.rc) as src, sqlite3.connect(db) as dst:src.backup(dst)
        with sqlite3.connect(db) as c:
            c.execute('UPDATE osakedata SET osake=?',(ticker,))
            c.execute("INSERT INTO osakedata VALUES('OTHER','2024-01-03',10,11,9,10,100,'usa')")
        if analysis.exists():analysis.unlink()
        with sqlite3.connect(analysis) as c:
            for table in ['analysis_findings','divergence_data','results_data']:
                c.execute(f'CREATE TABLE {table}(ticker TEXT)');c.execute(f"INSERT INTO {table} VALUES('OTHER')")
        calls=[]
        class Yahoo:
            @property
            def splits(self):
                calls.append(('splits',))
                return pd.Series([ratio],index=pd.to_datetime(['2024-01-04'])) if split else pd.Series(dtype=float)
            def history(self,*,start,end):
                calls.append(('history',start,end))
                return full if start=='2018-01-01' else daily
        monkeypatch.setattr(main.yf,'Ticker',lambda ticker:Yahoo())
        app=main.RawCandleApp.__new__(main.RawCandleApp)
        app.osakedata_db_path=str(db);app.data_dir=str(tmp_path);app.analysis_db_path=str(analysis)
        app._calculate_and_save_divergences=lambda *a,**k:(True,1,'')
        app._run_incremental_candlestick_analysis=lambda *a:(1,None)
        monkeypatch.setattr(main,'recompute_divergence_for_ticker',lambda *a,**k:(True,3,''))
        data.factory.rc_path=db;data.factory.yahoo_factory=lambda t:Yahoo()
        def snapshot(*a):
            if trigger=='held':raise bridge.SourceHold('action_split_holds' if split else 'source_quality_coverage_holds','SOURCE_ACTION_HELD' if split else 'SOURCE_OBSERVATIONS_MISSING')
            return 'MISSING_SOURCE_TICKER'
        monkeypatch.setattr(data.factory,'_snapshot',snapshot)
        monkeypatch.setattr(bridge,'ScheduledPriceFactory',lambda **k:data.factory)
        adapters,factory=bridge.scheduled_adapters(app,market='usa',fetch_until_exclusive='2024-01-06')
        monkeypatch.setattr(service,'_sleep_yahoo_after_history_range',lambda:None)
        monkeypatch.setattr(service,'_sleep_yahoo_after_ticker',lambda *a:None)
        plan=service.plan_ticker_update(candidate=service.StockUpdateTickerCandidate(ticker,'2024-01-02','2024-01-03','usa'),today='2024-01-05',fetch_until_exclusive='2024-01-06')
        batch=service.execute_stock_update_batch(osakedata_db_path=str(db),market='usa',plans=[plan],
            **{k:adapters[k] for k in ['stock_factory','sync_splits','maybe_backfill_splits','calculate_divergences','run_candlestick_analysis']})
        assert batch.tickers_failed==0 and batch.tickers_updated==1
        with sqlite3.connect(db) as c:
            values=c.execute('SELECT split_date,split_ratio,is_price_data_corrected FROM splits_data').fetchall()
            assert values==([('2024-01-04',ratio,1)] if split else [])
            assert c.execute("SELECT close FROM osakedata WHERE osake='OTHER'").fetchone()==(10,)
            if split:assert c.execute('SELECT DISTINCT close FROM osakedata WHERE osake=?',(ticker,)).fetchall()==[(41,)]
        result=batch.ticker_results[0]
        assert result.downstream_result.split_backfill_recomputed is split
        results.append((calls,rows(db),result.ohlcv_result.ohlcv_rows_inserted))
        # Repeated split callback is a no-op, with no request or rewrite.
        before=list(calls);assert adapters['maybe_backfill_splits'](ticker) is False;assert calls==before
    assert results[0]==results[1]
    assert data.factory.counts['withheld_yahoo_updated']==1
    assert data.factory.counts['withheld_yahoo_split_refreshed']==int(split)


@pytest.mark.parametrize('failure',['exception','empty','missing_session','nan','publication','interrupt'])
def test_failed_full_refresh_preserves_existing_rows_and_pending_split(tmp_path,monkeypatch,failure):
    db=_make_db(tmp_path);before=rows(db)
    response=frame(['2019-01-02','2020-01-02'])
    if failure=='missing_session':response=response.iloc[1:]
    if failure=='nan':response.loc[response.index[0],'Close']=float('nan')
    def history(**kw):
        if failure=='exception':raise RuntimeError('REQUEST_FAILED')
        if failure=='empty':return pd.DataFrame()
        return response
    monkeypatch.setattr(spb.yf,'Ticker',lambda t:SimpleNamespace(history=history))
    if failure=='publication':
        with sqlite3.connect(db) as c:c.execute("CREATE TRIGGER fail BEFORE INSERT ON osakedata WHEN NEW.osake='AAA' BEGIN SELECT RAISE(ABORT,'PUBLICATION_FAILED'); END")
    class Interrupted:
        # Keep the real guarded SQLite connection; intercept just the crash seam.
        def __init__(self, connection):self.connection=connection
        def __getattr__(self, name):return getattr(self.connection,name)
        def __enter__(self):self.connection.__enter__();return self
        def __exit__(self,*args):return self.connection.__exit__(*args)
        def execute(self,sql,*a,**k):
            result=self.connection.execute(sql,*a,**k)
            if sql.startswith('DELETE FROM osakedata'):raise KeyboardInterrupt('INTERRUPTED_AFTER_DELETE')
            return result
    connection=sqlite3.connect(db)
    with Interrupted(connection) if failure=='interrupt' else connection as c:
        if failure in {'exception','empty'}:assert spb.refetch_prices_from_yahoo(c,'AAA',replace_history=True)==0
        else:
            with pytest.raises((RuntimeError,sqlite3.IntegrityError,KeyboardInterrupt)):
                spb.refetch_prices_from_yahoo(c,'AAA',replace_history=True)
        assert spb.has_uncorrected_splits(c,'AAA')
    assert rows(db)==before


def test_refresh_failure_reaches_batch_as_failed_not_updated(data,monkeypatch,tmp_path):
    with sqlite3.connect(data.rc) as c:c.execute("INSERT INTO splits_data VALUES('TEST','2024-01-04',.5,0)")
    app=main.RawCandleApp.__new__(main.RawCandleApp);app.osakedata_db_path=str(data.rc);app.data_dir=str(tmp_path)
    monkeypatch.setattr(spb.yf,'Ticker',lambda t:SimpleNamespace(history=lambda **k:pd.DataFrame()))
    with pytest.raises(RuntimeError,match='SPLIT_HISTORY_REFRESH_FAILED.*SPLIT_HISTORY_NO_DATA'):
        app._maybe_backfill_splits_for_ticker('TEST')
    assert len(rows(data.rc))==2


def test_existing_writer_lock_excludes_second_operation(tmp_path):
    from services.missing_day_recovery import stock_update_operation_lock
    from rawcandle.scheduler.runner import SchedulerAlreadyRunningError
    db=tmp_path/'prices.db'
    with stock_update_operation_lock(db):
        with pytest.raises(SchedulerAlreadyRunningError):
            with stock_update_operation_lock(db):pytest.fail('second writer entered')


@pytest.mark.parametrize('failure',['empty','exception','partial','analysis'])
def test_real_app_split_failure_is_not_success_and_preserves_complete_prices(data,tmp_path,monkeypatch,failure):
    before=rows(data.rc)
    daily=frame(['2024-01-04']);full=frame(['2024-01-02','2024-01-03','2024-01-04'])
    class Yahoo:
        splits=pd.Series([.5],index=pd.to_datetime(['2024-01-04']))
        def history(self,*,start,end):
            if start!='2018-01-01':return daily
            if failure=='empty':return pd.DataFrame()
            if failure=='exception':raise RuntimeError('FULL_REQUEST_FAILED')
            return full.iloc[1:] if failure=='partial' else full
    monkeypatch.setattr(main.yf,'Ticker',lambda t:Yahoo())
    app=main.RawCandleApp.__new__(main.RawCandleApp)
    app.osakedata_db_path=str(data.rc);app.data_dir=str(tmp_path);app.analysis_db_path=str(tmp_path/'analysis.db')
    with sqlite3.connect(app.analysis_db_path) as c:
        for table in ['analysis_findings','divergence_data','results_data']:c.execute(f'CREATE TABLE {table}(ticker TEXT)')
    monkeypatch.setattr(main,'recompute_divergence_for_ticker',lambda *a,**k:(False,0,'ANALYSIS_FAILED'))
    app._calculate_and_save_divergences=lambda *a,**k:(True,0,'')
    app._run_incremental_candlestick_analysis=lambda *a:(0,None)
    adapters=app._build_stock_update_service_adapters()
    monkeypatch.setattr(service,'_sleep_yahoo_after_history_range',lambda:None)
    monkeypatch.setattr(service,'_sleep_yahoo_after_ticker',lambda *a:None)
    plan=service.plan_ticker_update(candidate=service.StockUpdateTickerCandidate('TEST','2024-01-02','2024-01-03','usa'),today='2024-01-05',fetch_until_exclusive='2024-01-06')
    result=service.execute_stock_update_batch(osakedata_db_path=str(data.rc),market='usa',plans=[plan],
        **{k:adapters[k] for k in ['stock_factory','sync_splits','maybe_backfill_splits','calculate_divergences','run_candlestick_analysis']})
    assert result.tickers_failed==1 and result.tickers_updated==0
    assert 'SPLIT_HISTORY_REFRESH_FAILED' in result.errors[0]
    if failure!='analysis':assert rows(data.rc)==before
    else:
        assert len(rows(data.rc))==3
        assert all(row[5]==41 for row in rows(data.rc))
    with sqlite3.connect(data.rc) as c:assert c.execute('SELECT is_price_data_corrected FROM splits_data').fetchall()==[(0,)]


def test_existing_writer_lock_excludes_second_intent(tmp_path):
    from services.missing_day_recovery import stock_update_operation_lock
    from rawcandle.scheduler.runner import SchedulerAlreadyRunningError
    with stock_update_operation_lock(tmp_path/'rc.db'):
        with pytest.raises(SchedulerAlreadyRunningError):
            with stock_update_operation_lock(tmp_path/'rc.db'):pytest.fail('second writer entered')
