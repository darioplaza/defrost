import unittest
from unittest.mock import patch, MagicMock
from defrost.s3_restore import restaurar_prefijo

class TestS3Restore(unittest.TestCase):

    @patch('defrost.s3_restore.s3')
    def test_restaurar_prefijo_lista_vacia(self, mock_s3):
        mock_s3.get_paginator.return_value.paginate.return_value = []
        restaurar_prefijo('fake-bucket', 'fake-prefix')
        mock_s3.get_paginator.assert_called_with('list_objects_v2')

    @patch('defrost.s3_restore.s3')
    def test_restaurar_prefijo_un_objeto_glacier(self, mock_s3):
        mock_s3.get_paginator.return_value.paginate.return_value = [
            {'Contents': [{'Key': 'objeto1'}]}
        ]
        mock_s3.head_object.return_value = {'StorageClass': 'GLACIER'}

        restaurar_prefijo('bucket', 'prefix')
        mock_s3.restore_object.assert_called_with(
            Bucket='bucket',
            Key='objeto1',
            RestoreRequest={
                'Days': 7,
                'GlacierJobParameters': {'Tier': 'Standard'}
            }
        )

if __name__ == '__main__':
    unittest.main()