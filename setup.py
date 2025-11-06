from setuptools import setup, find_packages
import os

# Read requirements
with open('requirements.txt') as f:
    requirements = f.read().splitlines()

# Read README for long description
readme_path = 'README.md'
if os.path.exists(readme_path):
    with open(readme_path, encoding='utf-8') as f:
        long_description = f.read()
else:
    long_description = "Frida AVD Setup Tool - Automate Frida installation on Android Virtual Devices"

setup(
    name="frida-avd-setup",
    version="1.0.0",
    description="Automate Frida installation on Windows host and Android Virtual Devices",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Frida AVD Setup Tool",
    author_email="",
    url="https://github.com/your-repo/frida-avd-setup",
    
    packages=find_packages(),
    package_dir={'': 'src'},
    
    install_requires=requirements,
    
    entry_points={
        'console_scripts': [
            'frida-avd-setup=main:cli',
        ],
    },
    
    include_package_data=True,
    package_data={
        '': [
            'config/*.yaml',
            'config/*.json',
            'scripts/android/*',
        ],
    },
    
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: Microsoft :: Windows",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Security",
        "Topic :: Software Development :: Debuggers",
        "Topic :: System :: Emulators",
    ],
    
    python_requires=">=3.6",
    
    keywords="frida android security reverse-engineering debugging avd emulator",
    
    project_urls={
        "Bug Reports": "https://github.com/your-repo/frida-avd-setup/issues",
        "Source": "https://github.com/your-repo/frida-avd-setup",
        "Documentation": "https://github.com/your-repo/frida-avd-setup/blob/main/README.md",
    },
)