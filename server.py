from aiohttp import web
import asyncio, json, secrets, string, time, math, os
from pathlib import Path
rooms={}
QUESTIONS=[['clean의 뜻은?', '청소하다', '그리다', '읽다', '요리하다'], ['draw의 뜻은?', '그리다', '보다', '씻다', '만들다'], ['picture의 뜻은?', '그림', '방', '책', '인형'], ['read의 뜻은?', '읽다', '노래하다', '춤추다', '자다'], ['room의 뜻은?', '방', '그림', '로봇', '집'], ['cook의 뜻은?', '요리하다', '청소하다', '읽다', '보다'], ['watch의 뜻은?', '보다', '그리다', '만들다', '자다'], ['‘씻다’에 알맞은 단어는?', 'wash', 'watch', 'make', 'sing'], ['‘만들다’에 알맞은 단어는?', 'make', 'read', 'clean', 'dance'], ['waiting의 뜻은?', '기다리는 중', '운전하는 중', '앉아 있는 중', '방향을 바꾸는 중'], ['driving의 뜻은?', '운전하는 중', '기다리는 중', '낭비하는 중', '걸음을 내딛는 중'], ['sitting의 뜻은?', '앉아 있는 중', '기다리는 중', '운전하는 중', '낭비하는 중'], ['watch → -ing 형태는?', 'watching', 'watchhing', 'watch', 'watchs'], ['dance → -ing 형태는?', 'dancing', 'danceing', 'dance', 'dances'], ['cook → -ing 형태는?', 'cooking', 'cookking', 'cook', 'cooks'], ['sleep → -ing 형태는?', 'sleeping', 'sleepping', 'sleep', 'sleeps'], ['clean → -ing 형태는?', 'cleaning', 'cleanning', 'clean', 'cleans'], ['make → -ing 형태는?', 'making', 'makeing', 'make', 'makes'], ['wash → -ing 형태는?', 'washing', 'washhing', 'wash', 'washs'], ['sing → -ing 형태는?', 'singing', 'singging', 'sing', 'sings'], ['나는 요리하고 있어요.', 'I’m cooking.', 'I’m cleaning the room.', 'I’m making a robot.', 'I’m drawing a picture.'], ['나는 방을 청소하고 있어요.', 'I’m cleaning the room.', 'I’m making a robot.', 'I’m drawing a picture.', 'I’m watching TV.'], ['나는 로봇을 만들고 있어요.', 'I’m making a robot.', 'I’m drawing a picture.', 'I’m watching TV.', 'I’m reading a book.'], ['나는 그림을 그리고 있어요.', 'I’m drawing a picture.', 'I’m watching TV.', 'I’m reading a book.', 'I’m cooking.'], ['나는 TV를 보고 있어요.', 'I’m watching TV.', 'I’m reading a book.', 'I’m cooking.', 'I’m cleaning the room.'], ['나는 책을 읽고 있어요.', 'I’m reading a book.', 'I’m cooking.', 'I’m cleaning the room.', 'I’m making a robot.'], ['I’m cooking. 의 뜻은?', '나는 요리하고 있어요.', '나는 로봇을 만들고 있어요.', '나는 그림을 그리고 있어요.', '나는 TV를 보고 있어요.'], ['I’m cleaning the room. 의 뜻은?', '나는 방을 청소하고 있어요.', '나는 그림을 그리고 있어요.', '나는 TV를 보고 있어요.', '나는 책을 읽고 있어요.'], ['I’m making a robot. 의 뜻은?', '나는 로봇을 만들고 있어요.', '나는 TV를 보고 있어요.', '나는 책을 읽고 있어요.', '나는 요리하고 있어요.'], ['I’m drawing a picture. 의 뜻은?', '나는 그림을 그리고 있어요.', '나는 책을 읽고 있어요.', '나는 요리하고 있어요.', '나는 방을 청소하고 있어요.'], ['I’m watching TV. 의 뜻은?', '나는 TV를 보고 있어요.', '나는 요리하고 있어요.', '나는 방을 청소하고 있어요.', '나는 로봇을 만들고 있어요.'], ['I’m reading a book. 의 뜻은?', '나는 책을 읽고 있어요.', '나는 방을 청소하고 있어요.', '나는 로봇을 만들고 있어요.', '나는 그림을 그리고 있어요.'], ['‘무엇을 하고 있니?’를 영어로?', 'What are you doing?', 'What is he doing?', 'Can you help me?', 'What is she doing?'], ['I ___ drawing a picture.', 'am', 'is', 'are', 'be'], ['‘저 좀 도와주실 수 있나요?’', 'Can you help me?', 'What are you doing?', 'Sure, I can.', 'Sorry, I can’t.'], ['Can you help me? 의 뜻은?', '저 좀 도와주실 수 있나요?', '무엇을 하고 있니?', '물론이죠.', '미안하지만, 안 돼요.'], ['Can you help me? (수락하기)', 'Sure, I can.', 'Sorry, I can’t.', 'I’m cooking.', 'What are you doing?'], ['Can you help me? (거절하기)', 'Sorry, I can’t.', 'Sure, I can.', 'I’m reading a book.', 'What is he doing?'], ['Sure, I can. 의 뜻은?', '물론이죠.', '미안하지만, 안 돼요.', '도와주실 수 있나요?', '무엇을 하고 있니?'], ['Sorry, I can’t. 의 뜻은?', '미안하지만, 안 돼요.', '물론이죠.', '도와주실 수 있나요?', '나는 요리하고 있어요.'], ['그는 무엇을 하고 있니?', 'What is he doing?', 'What is she doing?', 'What are you doing?', 'Can you help me?'], ['그녀는 무엇을 하고 있니?', 'What is she doing?', 'What is he doing?', 'What are you doing?', 'Can you help me?'], ['그는 요리하고 있어요.', 'He’s cooking.', 'She’s cooking.', 'He’s reading a book.', 'He’s watching TV.'], ['그는 춤추고 있어요.', 'He’s dancing.', 'She’s dancing.', 'He’s reading a book.', 'He’s watching TV.'], ['그는 설거지하고 있어요.', 'He’s washing dishes.', 'She’s washing dishes.', 'He’s reading a book.', 'He’s watching TV.'], ['그는 집을 청소하고 있어요.', 'He’s cleaning the house.', 'She’s cleaning the house.', 'He’s reading a book.', 'He’s watching TV.'], ['그녀는 노래하고 있어요.', 'She’s singing.', 'He’s singing.', 'She’s reading a book.', 'She’s watching TV.'], ['그녀는 자고 있어요.', 'She’s sleeping.', 'He’s sleeping.', 'She’s reading a book.', 'She’s watching TV.'], ['그녀는 인형을 만들고 있어요.', 'She’s making a doll.', 'He’s making a doll.', 'She’s reading a book.', 'She’s watching TV.'], ['She ___ making a doll.', 'is', 'am', 'are', 'be']]

def now(): return int(time.time()*1000)
MAX_ROOM=30
MAX_PLAYERS=150
MAX_ROOMS=15
SNAPSHOT_INTERVAL=.15
snapshot_tasks={}

def schedule_snapshot(ws,payload):
    previous=snapshot_tasks.get(ws)
    if previous and not previous.done(): return
    task=asyncio.create_task(deliver(ws,payload))
    snapshot_tasks[ws]=task
    task.add_done_callback(lambda t: snapshot_tasks.pop(ws,None) if snapshot_tasks.get(ws) is t else None)
async def deliver(ws, payload):
    if ws is None or ws.closed: return
    try:
        await asyncio.wait_for(ws.send_str(payload), timeout=.6)
    except (ConnectionError, RuntimeError, asyncio.TimeoutError):
        if not ws.closed:
            asyncio.create_task(ws.close(code=1013, message=b'Slow connection'))
def spend_attack(r,p):
    if r.get('learning','learning')=='normal': return True
    saved=p['saved']
    used=saved.get('attack_used',0)
    if used>=saved.get('correct',0): return False
    saved['attack_used']=used+1
    return True

def racers(r): return [p for p in r['players'].values() if not p.get('observer')]
def public(p): return {**{k:v for k,v in p.items() if k not in ('ws','token','saved','last_state')},'correct':p['saved'].get('correct',0),'attempts':p['saved'].get('attempts',0),'connected':p['ws'] is not None and not p['ws'].closed}
async def broadcast(r,typ,**kw):
    players=[public(p) for p in racers(r)]
    base=dict(type=typ,race_id=r.get('race_id',0),players=players,host=r['host'],room=r['code'],paused=r.get('paused',0),allow=r.get('allow',False),at=r['at'],duration=r['duration'],laps=r['laps'],deadline=r['deadline'],track=r.get('track','village'),learning=r.get('learning','learning'),now=now(),**{k:v for k,v in kw.items() if k not in ('at','duration','now')})
    if r.get('ended'):
        counts={}
        for player in racers(r):
            for a in player['saved'].get('learningLog',[]):
                if not a['ok']: counts[a['q']]=counts.get(a['q'],0)+1
        base['learning_report']=[dict(question=QUESTIONS[i][0],answer=QUESTIONS[i][1],wrong=n) for i,n in sorted(counts.items(),key=lambda x:-x[1])[:10]]
    clients=[p for p in r['players'].values() if p['ws'] is not None and not p['ws'].closed]
    if typ=='snapshot':
        payload=json.dumps(base,ensure_ascii=False,separators=(',',':'))
        for p in clients: schedule_snapshot(p['ws'],payload)
    else:
        await asyncio.gather(*(deliver(p['ws'],json.dumps(dict(base,id=p['id']),ensure_ascii=False,separators=(',',':'))) for p in clients))
async def index(req): return web.FileResponse(Path(__file__).with_name('index.html'))
async def ws_handler(req):
    ws=web.WebSocketResponse(heartbeat=20,max_msg_size=4096);await ws.prepare(req);r=None;pid=secrets.token_hex(8)
    async for msg in ws:
        if msg.type!=web.WSMsgType.TEXT: continue
        try: m=json.loads(msg.data);typ=m.get('type')
        except (ValueError,AttributeError): continue
        if typ in ('create','join') and r is None:
            if typ=='create':
                if len(rooms)>=MAX_ROOMS or sum(len(q['players']) for q in rooms.values())>=MAX_PLAYERS:
                    await ws.send_json(dict(type='error',message='서버 정원 초과: 다른 방 종료 후 다시 시도해 주세요.'));continue
                code=''.join(secrets.choice(string.ascii_uppercase+string.digits) for _ in range(6))
                while code in rooms: code=secrets.token_hex(3).upper()
                rooms[code]=dict(code=code,host=pid,players={},race_id=0,at=0,rank=0,duration=0,laps=2,deadline=0,ended=False,pending={},paused=0,allow=False,track='village')
            else: code=str(m.get('room','')).upper()
            target=rooms.get(code)
            resume=next((p for p in target['players'].values() if p['token']==m.get('token')),None) if target and m.get('token') else None
            if not target or (not resume and (len(target['players'])>=MAX_ROOM or sum(len(q['players']) for q in rooms.values())>=MAX_PLAYERS or (target['at'] and (not target['allow'] or target['ended'])))):
                await ws.send_json(dict(type='error',message='입장 불가: 방 코드, 인원 또는 경기 상태 확인'));continue
            try: i=max(0,min(7,int(m.get('i',0))))
            except (ValueError,TypeError): i=0
            r=target
            if resume:
                pid=resume['id'];old=resume['ws'];resume['ws']=ws
                if old and old is not ws: await old.close()
            else: r['players'][pid]=dict(id=pid,name=str(m.get('name') or 'Racer')[:16],i=i,p=0,lane=0,rank=0,ws=ws,token=secrets.token_hex(24),saved={},observer=typ=='create' and m.get('observer') is True)
            p=r['players'][pid]
            await ws.send_json(dict(type='session',race_id=r.get('race_id',0),token=p['token'],id=pid,room=r['code'],host=r['host'],players=[public(q) for q in racers(r)],at=r['at'],now=now(),duration=r['duration'],laps=r['laps'],deadline=r['deadline'],track=r['track'],learning=r.get('learning','learning'),paused=r['paused'],ended=r['ended'],saved=p['saved'],allow=r['allow']))
            if not r['at']: r['lobby_dirty']=True
        elif r and r['host']==pid and typ in ('pause','resume','stop','allow'):
            if typ=='allow': r['allow']=bool(m.get('allow'))
            elif r['at'] and not r['ended']:
                if typ=='pause' and not r['paused']: r['paused']=now()
                elif typ=='resume' and r['paused']: r['at']+=now()-r['paused']+3000;r['deadline']+=now()-r['paused']+3000 if r['deadline'] else 0;r['paused']=0
                elif typ=='stop':
                    r['ended']=True;r['paused']=0
                    for j,q in enumerate(sorted(racers(r),key=lambda q:(q['rank'] or 999,-q['p'])),1):q['rank']=j
            await broadcast(r,'control',ended=r['ended'])
        elif r and r['host']==pid and racers(r) and ((typ=='start' and not r['at']) or (typ=='rematch' and r['at'] and all(p['rank'] for p in racers(r)))):
            r['track']=m.get('track') if m.get('track') in ('village','ice','santa') else r.get('track','village')
            r['learning']=m.get('learning') if m.get('learning') in ('normal','learning','focus') else 'learning'
            r['race_id']=r.get('race_id',0)+1
            r['at']=now()+4000
            r['rank']=0
            try: d=int(m.get('duration',0))
            except (ValueError,TypeError): d=0
            r['duration']=max(60,min(1200,d)) if d else 0
            r['laps']=m.get('laps',2) if m.get('laps',2) in (1,2,3,5) else 2
            r['deadline']=0
            r['ended']=False;r['paused']=0
            r['pending'].clear()
            for j,p in enumerate(racers(r)):
                p.update(p=0,rank=0,finish_ms=None,last_attack=0,saved={},lane=[-.65,-.22,.22,.65][j%4])
            await broadcast(r,'start',now=now(),at=r['at'],duration=r['duration'])
        elif r and not r['players'][pid].get('observer') and not r['paused'] and typ=='attack' and r['at'] and now()>=r['at'] and not r['ended']:
            player=r['players'][pid];kind=m.get('kind');t=now()
            if player['rank'] or kind not in ('missile','fog','water','lightning'):continue
            if t-player.get('last_attack',0)<2200:
                await ws.send_json(dict(type='attackResult',kind=kind,ok=False));continue
            player['last_attack']=t
            others=[q for q in racers(r) if q['id']!=pid and not q['rank'] and q['ws'] is not None and not q['ws'].closed]
            if kind=='fog': targets=sorted([q for q in others if q['p']<player['p']],key=lambda q:player['p']-q['p'])[:3]
            elif kind=='lightning':targets=sorted(others,key=lambda q:abs(q['p']-player['p']))[:3]
            else:
                targets=[q for q in others if q['id']==m.get('target') and -35<q['p']-player['p']<=(1235 if kind=='missile' else 735)]
                if not targets:
                    await ws.send_json(dict(type='attackResult',kind=kind,ok=False));continue
            if not targets or not spend_attack(r,player):
                await ws.send_json(dict(type='attackResult',kind=kind,ok=False));continue
            await ws.send_json(dict(type='attackResult',kind=kind,ok=True))
            jobs=[]
            for q in targets:
                token=secrets.token_hex(8)
                r['pending'][token]=(pid,q['id'],kind,t)
                jobs.append(deliver(q['ws'],json.dumps(dict(type='attack',kind=kind,owner=pid,token=token))))
            await asyncio.gather(*jobs)
        elif r and typ=='hitAck':
            token=str(m.get('token','')); pending=r['pending'].get(token)
            if pending and pending[1]==pid and now()-pending[3]<5000:
                r['pending'].pop(token,None)
                owner=r['players'].get(pending[0]); victim=r['players'][pid]
                if owner:
                    try: await owner['ws'].send_json(dict(type='hitCam',kind=pending[2],blocked=bool(m.get('blocked')),target={k:victim[k] for k in ('id','name','i')}))
                    except (ConnectionError,RuntimeError,AttributeError): pass
        elif r and not r['players'][pid].get('observer') and not r['paused'] and not r['ended'] and typ=='banana' and r['at'] and now()>=r['at']:
            player=r['players'][pid]
            try:
                z=float(m['z']);lane=float(m['l']); ident=str(m['id'])[:32]
                assert math.isfinite(z) and math.isfinite(lane) and abs(z-player['p'])<80 and abs(lane)<=1.35 and not player['rank']
            except (ValueError,TypeError,KeyError,AssertionError): continue
            if not spend_attack(r,player): continue
            payload=json.dumps(dict(type='banana',owner=pid,z=z,l=lane,id=ident))
            await asyncio.gather(*(deliver(q['ws'],payload) for q in list(r['players'].values())))
        elif r and not r['players'][pid].get('observer') and typ=='removeBanana' and r['at']:
            payload=json.dumps(dict(type='removeBanana',id=str(m.get('id',''))[:32]))
            await asyncio.gather(*(deliver(q['ws'],payload) for q in list(r['players'].values())))
        elif r and not r['players'][pid].get('observer') and not r['paused'] and not r['ended'] and typ=='learnAnswer' and r['at'] and now()>=r['at']:
            player=r['players'][pid];saved=player['saved'];qid=m.get('q');choice=m.get('choice');serial=m.get('serial')
            if player['rank'] or m.get('race_id')!=r['race_id'] or type(qid) is not int or not 0<=qid<len(QUESTIONS) or type(choice) is not int or not 1<=choice<=4 or type(serial) is not int or serial<=saved.get('quizSerial',0):continue
            log=saved.setdefault('learningLog',[])
            if len(log)>=300:continue
            log.append(dict(q=qid,ok=choice==1));saved['quizSerial']=serial;saved['correct']=sum(a['ok'] for a in log);saved['attempts']=len(log)
        elif r and not r['players'][pid].get('observer') and not r['paused'] and typ=='state' and r['at'] and now()>=r['at']-100:
            p=r['players'][pid]
            if p['rank'] or r['ended']: continue
            t=now()
            if t-p.get('last_state',0)<45 and not (not r['duration'] and m.get('finish')): continue
            p['last_state']=t
            try: z=float(m['p']);lane=float(m['lane']);assert math.isfinite(z) and math.isfinite(lane)
            except (ValueError,TypeError,KeyError,AssertionError): continue
            p['p']=max(p['p'],min(250000 if r['duration'] else 2400*r['laps'],z));p['lane']=max(-1.35,min(1.35,lane))
            p['saved'].update({k:m[k] for k in ('boosts','charge') if isinstance(m.get(k),(int,float)) and math.isfinite(m[k])})
            if not r['duration'] and p['p']>=2400*r['laps']:
                r['rank']+=1;p['rank']=r['rank'];p['finish_ms']=max(0,t-r['at'])
                if not r['deadline']:r['deadline']=t+60000
                if all(q['rank'] for q in racers(r)):r['ended']=True
    if r and pid in r['players'] and r['players'][pid]['ws'] is ws:
        r['players'][pid]['ws']=None
        r['players'][pid]['disconnected']=now()
        r['lobby_dirty']=True
    return ws
async def room_tick(r):
    t=now()
    # Retain disconnected players in a live race for reconnection; reclaim idle lobbies.
    if not r['at']:
        for pid,p in list(r['players'].items()):
            if pid!=r['host'] and p['ws'] is None and t-p.get('disconnected',t)>120000:
                r['players'].pop(pid,None)
                r['lobby_dirty']=True
    if not any(p['ws'] is not None and not p['ws'].closed for p in r['players'].values()) and all(t-p.get('disconnected',t)>300000 for p in r['players'].values()):
        rooms.pop(r['code'],None);return
    if not r['at'] and r.pop('lobby_dirty',False):
        await broadcast(r,'lobby')
    if r['at']:
        r['pending']={k:v for k,v in r['pending'].items() if t-v[3]<5000}
        if not r['ended'] and not r['paused'] and ((r['duration'] and t>=r['at']+r['duration']*1000) or (not r['duration'] and r['deadline'] and t>=r['deadline'])):
            r['ended']=True
            for j,p in enumerate(sorted(racers(r),key=lambda p:(p['rank'] or 999,-p['p'])),1):p['rank']=j
        if not r['ended'] or t-r.get('last_final',0)>=1000:
            if r['ended']: r['last_final']=t
            await broadcast(r,'snapshot',ended=r['ended'])
async def tick(app):
    running={}
    try:
        while True:
            await asyncio.sleep(SNAPSHOT_INTERVAL)
            for code,task in list(running.items()):
                if task.done():
                    running.pop(code)
                    try: task.result()
                    except Exception: app.logger.exception('Room tick failed')
            for code,r in list(rooms.items()):
                if code not in running: running[code]=asyncio.create_task(room_tick(r))
    finally:
        for task in running.values(): task.cancel()
        await asyncio.gather(*running.values(),return_exceptions=True)
async def background(app):
    task=asyncio.create_task(tick(app));yield;task.cancel()
    try:await task
    except asyncio.CancelledError:pass
async def health(req): return web.Response(text='OK')
async def status(req):
    return web.json_response(dict(version=35,rooms=len(rooms),connected=sum(p['ws'] is not None and not p['ws'].closed for r in rooms.values() for p in r['players'].values()),reserved=sum(len(r['players']) for r in rooms.values()),capacity=MAX_PLAYERS,room_capacity=MAX_ROOM))
async def teacher(req): return web.FileResponse(Path(__file__).with_name('teacher.html'))
app=web.Application();app.router.add_get('/teacher',teacher);app.router.add_get('/health',health);app.router.add_get('/status',status);app.router.add_get('/',index);app.router.add_get('/ws',ws_handler);app.cleanup_ctx.append(background)
if __name__=='__main__':web.run_app(app,host='0.0.0.0',port=int(os.getenv('PORT','8080')))
