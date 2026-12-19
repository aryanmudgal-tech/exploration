# Small, polite static-HTML test: one robots.txt read and one homepage read per sampled Texas .gov domain.
# No messages are sent to any chat widget; no JavaScript is executed; default client identity.
import csv, random, re, sys, json, urllib.request, urllib.robotparser, concurrent.futures, ssl, time
BASE='/private/tmp/claude-501/s/135989968139/scratchpad/work/second/K08/dl'
rows=list(csv.DictReader(open(BASE+'/current-full.csv',encoding='utf-8-sig')))
tx=[r for r in rows if r['State']=='TX']
state=[r for r in tx if r['Domain type'].startswith('State')]
local=[r for r in tx if r['Domain type'] in ('City','County')]
random.seed(20261218)
sample=state+random.sample(local,180)
UA='Python-urllib/3 (research sample; single homepage read)'
PAT={
 'intercom':r'widget\.intercom\.io|intercomSettings','drift':r'js\.driftt\.com','tidio':r'code\.tidio\.co','tawk':r'embed\.tawk\.to',
 'zendesk':r'static\.zdassets\.com|zopim','livechat':r'cdn\.livechatinc\.com','olark':r'static\.olark\.com','crisp':r'client\.crisp\.chat',
 'freshchat':r'wchat\.freshchat\.com|fw-cdn\.com','hubspot_script':r'js\.hs-scripts\.com','salesforce_chat':r'embeddedservice|esw\.min\.js|salesforceliveagent',
 'genesys':r'mypurecloud\.com|genesys\.cloud|genesys-bootstrap','ms_botframework':r'botframework|directline|copilotstudio|powerva\.microsoft',
 'dialogflow':r'df-messenger|dialogflow','watson':r'watsonAssistantChatOptions|assistant\.watson','amazon_connect':r'amazon-connect-chat|connect-chat-interface',
 'kore':r'kore\.ai','ada':r'static\.ada\.support','botpress':r'botpress','voiceflow':r'voiceflow','citibot':r'citibot','polimorphic':r'polimorphic',
 'frase_civicplus':r'frase\.io|chatbot\.civicplus|cpchatbot','quiq':r'goquiq\.com|quiq-chat','comm100':r'comm100','liveperson':r'lpsnmedia|liveperson',
 'chatbase':r'chatbase\.co','capacity':r'capacity\.com','podium':r'podium\.com','smartsupp':r'smartsupp','jivo':r'jivosite|jivochat','userlike':r'userlike',
 'landbot':r'landbot','yellow':r'yellow\.ai|yellowmessenger','boost':r'boost\.ai','customgpt':r'customgpt','elfsight':r'elfsight','gtm':r'googletagmanager\.com/gtm',
 'generic_chatbot_word':r'chatbot|chat-bot|virtual assistant|virtual-assistant|ai assistant|ai-assistant',
}
ctx=ssl.create_default_context()
def get(url,limit=1500000):
    req=urllib.request.Request(url,headers={'User-Agent':UA})
    with urllib.request.urlopen(req,timeout=12,context=ctx) as r:
        return r.status, r.geturl(), r.read(limit).decode('utf-8','ignore')
def one(r):
    d=r['Domain name'].lower(); out={'domain':d,'type':r['Domain type']}
    try:
        try:
            s,_,rb=get('https://'+d+'/robots.txt',200000)
            rp=urllib.robotparser.RobotFileParser(); rp.parse(rb.splitlines())
            if not rp.can_fetch(UA,'https://'+d+'/'):
                out['status']='robots_disallow'; return out
        except Exception as e:
            pass  # no robots.txt readable: treated as no restriction
        s,final,body=get('https://'+d+'/')
        out['status']=s; out['final']=final; out['bytes']=len(body)
        low=body.lower()
        out['hits']=[k for k,p in PAT.items() if re.search(p,low)]
    except urllib.error.HTTPError as e:
        out['status']='http_%d'%e.code
    except Exception as e:
        out['status']='error:'+type(e).__name__
    return out
res=[]
with concurrent.futures.ThreadPoolExecutor(8) as ex:
    for o in ex.map(one,sample): res.append(o)
json.dump(res,open(BASE+'/tx/tx_sample_results.json','w'),indent=1)
print('done',len(res))
