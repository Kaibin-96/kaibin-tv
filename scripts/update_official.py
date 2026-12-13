"""Fetch public Atom metadata from reviewed official channel IDs only; never extract media."""
import datetime as dt
import json
import pathlib
import re
import urllib.request
import xml.etree.ElementTree as ET
CHANNELS = ('UCZ8ZJNzzIiDQFuGxdGTyWcQ','UCDyMUzlmyxAYiMravkxdDLQ','UCI70JGG0hJS306Q-hGWfB7Q','UCm5U4zqpahzyNXBv5ZT51Jw','UCvH6u_Qzn5RQdz9W198umDw','UCJZTvwnKU0PBH4dhDJkFyZw')
NS={'a':'http://www.w3.org/2005/Atom','yt':'http://www.youtube.com/xml/schemas/2015'}
ROOT=pathlib.Path(__file__).resolve().parents[1]
def parse(data, channel):
    root=ET.fromstring(data)
    if root.findtext('yt:channelId',namespaces=NS)!=channel:
        raise ValueError('Unexpected feed channel')
    items=[]
    for entry in root.findall('a:entry',NS):
        video=entry.findtext('yt:videoId',namespaces=NS) or ''
        creator=entry.findtext('yt:channelId',namespaces=NS)
        title=entry.findtext('a:title',namespaces=NS) or ''
        published=entry.findtext('a:published',namespaces=NS) or ''
        if not re.search(r'会员专享|会员专属|members?[- ]only|会员抢先',title,re.I) and creator==channel and re.fullmatch(r'[\w-]{11}',video,flags=re.ASCII) and title:
            items.append(dict(channel=channel,video=video,title=title[:180],published=published))
    return items

def main():
    path=ROOT/'data/official-uploads.json'
    old=json.loads(path.read_text(encoding='utf-8'))
    items={x['video']:x for x in old.get('items',[]) if x.get('channel') in CHANNELS}
    good=0
    checks={}
    now=dt.datetime.now(dt.timezone.utc)
    for channel in CHANNELS:
        try:
            req=urllib.request.Request('https://www.youtube.com/feeds/videos.xml?channel_id='+channel,headers={'User-Agent':'KaibinTV/3.1 feed reader'})
            with urllib.request.urlopen(req,timeout=20) as r:
                rows=parse(r.read(2_000_001),channel)
            items={k:v for k,v in items.items() if v['channel']!=channel}
            items.update({x['video']:x for x in rows})
            good+=1
            checks[channel]='ok'
        except (OSError,ValueError,ET.ParseError) as e:
            checks[channel]='unavailable'
            print(channel, 'feed unavailable:',type(e).__name__)
    if not good:
        print('All feeds unavailable; preserving previous entries.')
    data=dict(updated=now.isoformat() if good else old.get('updated'),checked=now.isoformat(),successful_channels=good,total_channels=len(CHANNELS),checks=checks,items=sorted(items.values(),key=lambda x:x['published'],reverse=True)[:100])
    temporary=path.with_suffix('.tmp')
    temporary.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    temporary.replace(path)
    print(f'{good}/{len(CHANNELS)} channels updated; {len(data["items"])} items')
if __name__=='__main__': main()
