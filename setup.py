from setuptools import setup, find_packages

setup(
    name='mypackages',
    version='0.1',
    packages=find_packages(exclude=['tests']),
    licence='MIT',
    description= 'EDSA Python package for top n items in an array.',
     long_description=open('README.md').read(),
    install_requires=['numpy'],
    url='https://github.com/EDSA/mypackages',
    author='Fredah; RDS',
    author_email='fredahnjagih15@gmail.com'
)