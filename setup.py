#!/usr/bin/env python

from setuptools import setup


setup(
    name='ansible-test',
    version='1.1.0',
    description='An Ansible Testing Framework for Humans',
    url='https://github.com/nylas/ansible-test/',
    include_package_data=True,
    packages=['ansible_test', 'ansible_test.resources'],
    package_data={
        'ansible_test': [
            'resources/Dockerfile.j2',
            'resources/inventory.yml',
            'resources/playbook.yml',
        ],
    },
    entry_points={
        'console_scripts': [
            'ansible-test=ansible_test.cli:main',
        ],
    },
    install_requires=['Jinja2'],
    python_requires='>=3.7',
)
