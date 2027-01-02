import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_conda_installed(host):
    conda = host.file('/usr/local/anaconda/bin/conda')

    assert conda.exists
    assert conda.user == 'root'


def test_conda_layout(host):
    assert host.file('/usr/local/anaconda').is_directory
    assert host.file('/usr/local/anaconda/bin').is_directory


def test_bzip2_installed(host):
    bzip2 = host.package('bzip2')

    assert bzip2.is_installed
