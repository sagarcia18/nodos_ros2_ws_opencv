from setuptools import setup
from setuptools import find_packages

package_name = 'practica_percepcion'

setup(
  name=package_name,
  version='0.0.1',
  packages=[package_name],
  data_files=[
      ('share/ament_index/resource_index/packages',
        ['resource/' + package_name]),
      ('share/' + package_name, ['package.xml']),
    ],
    
  install_requires=['setuptools'],
  zip_safe=True,
  maintainer='Juanvel ROS',
  maintainer_email='juenvel@universidad.edu',
  description='Nodos de percepción visual para práctica con ROS2 Humble y OpenCV',
  license='MIT',
  entry_points={
    'console_scripts': [
    'color_filter_node = practica_percepcion.color_filter_node:main',
    'edge_detector_node = practica_percepcion.edge_detector_node:main',
    'motion_detector_node = practica_percepcion.motion_detector_node:main',
    'face_detector_node = practica_percepcion.face_detector_node:main',
    ],
    },
)
