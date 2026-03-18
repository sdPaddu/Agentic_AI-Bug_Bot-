from setuptools import setup

setup(
    name='bugbot',
    version='0.1',
    py_modules=['bugbot', 'llm_engine'],
    install_requires=[
        'transformers',
        'torch'
    ],
    entry_points={
        'console_scripts': [
            'bugbot = bugbot:main',
        ],
    },
)
