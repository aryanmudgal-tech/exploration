# Retry only the connection-error domains once with the www. host (single homepage read each).
import json, urllib.request, ssl, concurrent.futures, collections, re
B='/private/tmp/claude-501/s/135989968139/scratchpad/work/second/K08/dl/tx/'
r=json.load(open(B+'tx_sample_results.json'))
err=[x for x in r if str(x['status']).startswith('error')]
UA='Python-urllib/3 (research sample; single homepage read)'
ctx=ssl.create_default_context()
PAT=r'citibot|polimorphic|botframework|copilotstudio|amazon-connect-chat|embeddedservice|intercom|tidio|tawk\.to|zdassets|livechatinc|frase\.io|df-messenger|watsonassistant|chatbot'
def one(x):
    d=x['domain']
    try:
        req=urllib.request.Request('https://www.'+d+'/',headers={'User-Agent':UA})
        with urllib.request.urlopen(req,timeout=12,context=ctx) as resp:
            body=resp.read(1500000).decode('utf-8','ignore').lower()
            return d,resp.status,sorted(set(re.findall(PAT,body)))
    except urllib.error.HTTPError as e: return d,'http_%d'%e.code,[]
    except Exception as e: return d,'error',[]
with concurrent.futures.ThreadPoolExecutor(8) as ex: out=list(ex.map(one,err))
json.dump(out,open(B+'tx_retry_results.json','w'))
print(len(out),collections.Counter(str(s) for _,s,_ in out))
for d,s,h in out:
    if h: print(d,s,h)
