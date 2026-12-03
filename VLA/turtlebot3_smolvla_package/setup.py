from setuptools import find_packages, setup

package_name = 'turtlebot3_smolvla'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='cyse-492-group13',
    maintainer_email='cyse-492-group13@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'smolvla_inference = turtlebot3_smolvla.inference_node:main',
            'action_controller = turtlebot3_smolvla.action_controller:main',
        ],
    },
)
