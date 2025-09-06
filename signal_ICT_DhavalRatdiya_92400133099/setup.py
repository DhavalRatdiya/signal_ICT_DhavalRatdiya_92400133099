from setuptools import setup, find_packages

setup(
    name="signal_ICT_DhavalRatdiya_92400133099",  # all lowercase
    version="0.1.1",  # bump version if 0.1.0 already uploaded
    packages=find_packages(),
    install_requires=["numpy", "matplotlib"],
    description="Custom Python package for signal generation",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Dhaval Ratdiya",
    author_email="dhavalratdiya09@gmail.com",
    url="https://github.com/DhavalRatdiya/signal_ICT_DhavalRatdiya_92400133099.git",
)