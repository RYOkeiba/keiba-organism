"""Bounded reads of official racing sites, no proxy, no odds/payout endpoints."""
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit, urlencode
from urllib.request import Request, urlopen

HOSTS = {"www.jra.go.jp", "jra.go.jp", "www.keiba.go.jp", "keiba.go.jp"}


class SourceError(RuntimeError):
    pass


class Fetch:
    def __init__(self, *, minimum_interval=1.2, batch_cap=100, sleeps=time.sleep,
                 clock=time.monotonic, opener=urlopen):
        self.interval, self.cap = minimum_interval,batch_cap
        self.sleep,self.clock,self.opener=sleeps,clock,opener
        self.requests=0
        self.last_start=None
        self.cache={}

    def __call__(self,url):
        return self._read(url)

    def post_form(self, url, data):
        target=urlsplit(url)
        if target.netloc not in {"www.jra.go.jp","jra.go.jp"} or target.path not in {
            "/JRADB/accessD.html","/JRADB/accessS.html"
        } or set(data)!={"CNAME"} or not isinstance(data["CNAME"],str) or len(data["CNAME"])>100:
            raise SourceError("Unexpected JRA read-only form request")
        return self._read(url,urlencode(data).encode("ascii"))

    def _read(self,url,body=None):
        target=urlsplit(url)
        cache_key=(url,body)
        if target.scheme!="https" or target.netloc not in HOSTS or target.fragment:
            raise SourceError("Untrusted source URL")
        if cache_key in self.cache:
            return self.cache[cache_key]
        for attempt in range(2):
            if self.requests>=self.cap:
                raise SourceError("Per-run official request budget exhausted")
            if self.last_start is not None:
                self.sleep(max(0,self.interval-(self.clock()-self.last_start)))
            self.requests+=1
            self.last_start=self.clock()
            try:
                req=Request(url,data=body,headers={"User-Agent":"HistoricalFlatRaceResearch (read-only)",
                                         "Accept":"text/html,application/xhtml+xml"})
                with self.opener(req,timeout=12) as reply:
                    check=urlsplit(reply.geturl())
                    if check.scheme!="https" or check.netloc not in HOSTS:
                        raise SourceError("Unexpected official redirect")
                    raw=reply.read(4_000_001)
                    if len(raw)>4_000_000:
                        raise SourceError("Official page exceeded read limit")
                    preferred=reply.headers.get_content_charset()
                    for enc in dict.fromkeys(filter(None,(preferred,"utf-8","cp932","euc-jp"))):
                        try:
                            val=raw.decode(enc)
                            self.cache[cache_key]=val
                            return val
                        except (UnicodeError,LookupError):
                            continue
                    raise SourceError("Official page encoding not recognized")
            except HTTPError as error:
                # A rate-limit or denial is respected, not retried by changing identity.
                if error.code in (401,403,404,429) or error.code<500 or attempt:
                    raise SourceError(f"{target.netloc} HTTP {error.code}") from error
            except (TimeoutError,URLError):
                if attempt:
                    raise SourceError(f"{target.netloc} connection failed") from None
