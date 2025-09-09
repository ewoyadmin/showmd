#!/usr/bin/env python3
from setuptools import setup

setup(
    name='showmd',
    version='1.0.0',
    description='Convert markdown files to HTML and display in browser',
    author='Your Name',
    py_modules=['showmd'],
    install_requires=[
        'markdown',
    ],
    entry_points={
        'console_scripts': [
            'showmd=showmd:main',
        ],
    },
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
)