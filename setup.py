from setuptools import setup, find_packages

setup(
    name='defrost',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'boto3',
    ],
    entry_points={
        'console_scripts': [
            'defrost-cli = defrost.main:main',
        ],
    },
    author='Darío Plaza - darioplaza@gmail.com',
    description='Herramienta para restauración de objetos S3 en frío (Glacier, Deep Archive)',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.8',
)