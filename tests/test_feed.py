import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from update_official import parse, CHANNELS
class FeedTest(unittest.TestCase):
    def test_feed(self):
        c=CHANNELS[0]
        xml=f'''<feed xmlns="http://www.w3.org/2005/Atom" xmlns:yt="http://www.youtube.com/xml/schemas/2015"><yt:channelId>{c}</yt:channelId><entry><yt:channelId>{c}</yt:channelId><yt:videoId>1qF0uiiuF3k</yt:videoId><title>Public fixture</title><published>2026-12-13</published></entry><entry><yt:channelId>{c}</yt:channelId><yt:videoId>lWH8PsbC6DM</yt:videoId><title>会员专享</title></entry><entry><yt:channelId>wrong</yt:channelId><yt:videoId>guO5E88iiYA</yt:videoId><title>Wrong channel</title></entry></feed>'''
        self.assertEqual(len(parse(xml,c)),1)
        with self.assertRaises(ValueError):parse(xml,CHANNELS[1])
if __name__=='__main__':unittest.main()
