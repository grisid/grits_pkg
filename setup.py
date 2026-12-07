from setuptools import find_packages, setup

package_name = 'grits_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name, package_name+'.scripts'],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='oxid',
    maintainer_email='oxid@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'even_pub = grits_pkg.even_number_publisher:main',
            'overflow_listener = grits_pkg.overflow_listener:main',
        ],
    },
)
