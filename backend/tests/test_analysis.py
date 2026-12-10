from fastapi.testclient import TestClient
from app.main import app
from app.services.ai_service import analyze
from app.validators.requirement_validator import validate

client=TestClient(app)

def test_health():
    assert client.get('/health').json()['status']=='ok'

def test_short_input_rejected():
    assert client.post('/analyze',json={'request':'tiny'}).status_code==422

def test_rule_fallback_has_exact_evidence_and_missing_fields():
    result=analyze('Build a modern website for my business as soon as possible.')
    assert result['mode'].startswith('rule-based fallback')
    assert result['unclear'] and all(x['evidence'] in result['original_request'] for x in result['unclear'])
    assert any('budget' in x['text'].lower() for x in result['missing'])

def test_validator_discards_fabricated_evidence():
    result=validate({'original_request':'Build a website','confirmed':[{'text':'A mobile app','evidence':'Build a mobile app'}], 'unclear':[{'text':'Modern','evidence':'sleek modern style'}], 'missing':[{'text':'Budget','reason':'Not stated','evidence':'$500'}]})
    assert result['confirmed']==[] and result['unclear']==[]
    assert result['missing']==[{'text':'Budget','reason':'Not stated'}]

def test_explicit_details_remain_confirmed():
    text='Build a website with three pages and a contact form.'
    result=analyze(text)
    assert any('three pages' in x['evidence'] for x in result['confirmed'])
    assert any('contact form' in x['evidence'] for x in result['confirmed'])

def test_generate_endpoint():
    analysis=analyze('Build a modern website.')
    res=client.post('/generate',json={'analysis':analysis})
    assert res.status_code==200
    body=res.json()
    assert body['brief']['budget']=='To be confirmed'
    assert body['questions']
