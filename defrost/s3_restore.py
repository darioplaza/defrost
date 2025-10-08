import boto3
import botocore.exceptions

s3 = boto3.client('s3')

def restaurar_objeto(bucket, key):
    try:
        s3.restore_object(
            Bucket=bucket,
            Key=key,
            RestoreRequest={
                'Days': 7,
                'GlacierJobParameters': {'Tier': 'Standard'}
            }
        )
        print(f"[INICIADA] Restauración para: {key}")
    except botocore.exceptions.ClientError as e:
        if e.response['Error']['Code'] == 'RestoreAlreadyInProgress':
            print(f"[EN PROGRESO] Ya se está restaurando: {key}")
        elif e.response['Error']['Code'] == 'InvalidObjectState':
            print(f"[NO NECESARIA] El objeto {key} no requiere restauración.")
        else:
            print(f"[ERROR] {key}: {e}")

def restaurar_prefijo(bucket, prefix):
    paginator = s3.get_paginator('list_objects_v2')
    pages = paginator.paginate(Bucket=bucket, Prefix=prefix)

    total = 0
    for page in pages:
        for obj in page.get('Contents', []):
            key = obj['Key']
            try:
                head = s3.head_object(Bucket=bucket, Key=key)
                clase = head.get('StorageClass', 'STANDARD')

                if clase in ['GLACIER', 'DEEP_ARCHIVE']:
                    restaurar_objeto(bucket, key)
                    total += 1
                elif clase == 'GLACIER_IR':
                    print(f"[DISPONIBLE] {key} está en GLACIER_IR, sin restauración.")
                else:
                    print(f"[SIN CAMBIO] {key} ya está disponible ({clase}).")
            except Exception as e:
                print(f"[FALLO] {key}: {e}")

    print(f"Proceso finalizado. Objetos solicitados para restauración: {total}")