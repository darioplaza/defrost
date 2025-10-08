import argparse
from defrost.s3_restore import restaurar_prefijo

def main():
    parser = argparse.ArgumentParser(description="Restaurar objetos de S3 desde Glacier o Deep Archive.")
    parser.add_argument('--bucket', required=True, help='Nombre del bucket S3')
    parser.add_argument('--prefix', required=True, help='Prefijo a restaurar')
    args = parser.parse_args()

    restaurar_prefijo(args.bucket, args.prefix)

if __name__ == '__main__':
    main()