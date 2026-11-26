# Busca as 5 últimas notícias da ANEEL (API do portal gov.br) e grava aneel.json.
# Roda no GitHub Actions; o FatAnalytics lê o aneel.json pela api.github.com.
import json, urllib.request, datetime, sys

URL = ('https://www.gov.br/aneel/++api++/pt-br/assuntos/noticias/@search'
       '?portal_type=News%20Item&sort_on=effective&sort_order=descending&b_size=5'
       '&metadata_fields=effective&metadata_fields=Description')

try:
    req = urllib.request.Request(URL, headers={'Accept': 'application/json', 'User-Agent': 'Mozilla/5.0 (FatAnalytics)'})
    dados = json.load(urllib.request.urlopen(req, timeout=60))
except Exception as e:
    print('Não consegui buscar agora; mantenho o aneel.json anterior:', e)
    sys.exit(0)

itens = []
for i in dados.get('items', [])[:5]:
    try:
        img = i['@id'] + '/' + i['image_scales']['image'][0]['scales']['mini']['download']
    except Exception:
        img = ''
    itens.append({'titulo': i.get('title', ''), 'resumo': i.get('description') or '',
                  'data': i.get('effective') or '', 'url': i['@id'], 'img': img})

if itens:
    agora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3)))
    with open('aneel.json', 'w', encoding='utf-8') as f:
        json.dump({'atualizado': agora.strftime('%Y-%m-%d %H:%M:%S'), 'itens': itens}, f, ensure_ascii=False, indent=1)
    for x in itens:
        print(x['data'][:16], '|', x['titulo'])
