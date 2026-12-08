"""Read model-bound training receipts without redistributing raw web corpora."""
import hashlib
import json


def verified_training_receipt(code, source, lexicons):
    path = source / f'{code}.training.json'
    if not path.exists(): return None
    receipt = json.loads(path.read_text())
    if (receipt.get('format') != 1 or receipt.get('code') != code
            or type(receipt.get('sentenceCount')) is not int or receipt['sentenceCount'] <= 0
            or not isinstance(receipt.get('modelVersion'), str) or not receipt['modelVersion']):
        raise ValueError(code + ': invalid training receipt')
    for key, asset in [
        ('vocabularySHA256', lexicons/f'{code}.bpevocab'),
        ('weightsSHA256', lexicons/f'{code}.mlmodelc/weights/weight.bin'),
        ('graphSHA256', lexicons/f'{code}.mlmodelc/model.mil'),
    ]:
        if hashlib.sha256(asset.read_bytes()).hexdigest() != receipt.get(key):
            raise ValueError(code + ': training receipt does not match ' + key)
    portable = lexicons/f'{code}.clm'
    if portable.exists() and hashlib.sha256(portable.read_bytes()).hexdigest() != receipt.get('portableSHA256'):
        raise ValueError(code + ': training receipt does not match portableSHA256')
    return receipt
