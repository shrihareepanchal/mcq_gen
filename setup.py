from setuptools import find_packages, find_packages,setup

setup(
    name='mcq_gen',
    version='0.1.0',
    author='Shree',
    author_email='shriharee0004@gmail.com',
    install_requires=["openai","langchain","streamlit","python-dotenv","pyPDF2"],
    packages=find_packages()
)