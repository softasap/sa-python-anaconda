sa_python_anaconda
==================
[![Build Status](https://github.com/softasap/sa-python-anaconda/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-python-anaconda/actions?query=workflow%3ACI)

Installs [Anaconda](https://www.anaconda.com/) (data science flavor of Python)
under `/usr/local` and exposes it via a `/usr/local/anaconda` symlink, so
`/usr/local/anaconda/bin/conda` is the canonical entry point.

Example of usage:

Simple

```YAML

     - {
         role: "sa_python_anaconda"
       }


```

Advanced

```YAML

     - {
         role: "sa_python_anaconda",
         anaconda_version: '2026.07-1',
         anaconda_python: 3,
         option_anaconda_addtoprofile: false,
         option_anaconda_update_packages: true,
         anaconda_group: root,
         anaconda_base_dir: /usr/local,
         anaconda_additional_packages: []
       }


```

Role variables (defaults, see `defaults/main.yml`):

| Variable | Default | Purpose |
|----------|---------|---------|
| `anaconda_version` | `'2026.07-1'` | Anaconda3 release from repo.anaconda.com/archive |
| `anaconda_python` | `3` | Major python (2 or 3) of the installer |
| `anaconda_base_dir` | `/usr/local` | Where the versioned install dir is created |
| `anaconda_install_dir` | `{{ anaconda_base_dir }}/{{ anaconda_name }}` | Versioned install directory |
| `anaconda_current_dir` | `{{ anaconda_base_dir }}/anaconda` | Stable symlink to the install dir |
| `anaconda_conda_bin` | `{{ anaconda_current_dir }}/bin/conda` | Conda executable path |
| `option_anaconda_addtoprofile` | `false` | Drop `/etc/profile.d/anaconda_profile.sh` adding conda to PATH |
| `option_anaconda_update_packages` | `true` | Run `conda update -y --all` after install |
| `anaconda_additional_packages` | `[]` | Extra conda packages to install |
| `anaconda_group` | `root` | Group ownership of the install dir (made group-writable) |

Supported platforms: Ubuntu (jammy, noble), Debian (bookworm, trixie),
Rocky Linux 9. Alpine/musl is intentionally NOT supported: Anaconda/Miniconda
binaries are glibc-linked and do not run on musl-based distributions.

Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa_python_anaconda` role using the command


`
   ansible-galaxy install softasap.sa_python_anaconda
`

the role will be available in the folder `roles/softasap.sa_python_anaconda`
(with older galaxy clients: `library/softasap.sa_python_anaconda`).
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa_python_anaconda"
       }

```


Testing (molecule)
------------------

Tests run through the repo Poetry environment (molecule 25.1.0, ansible 2.18.x):

```
poetry install
make molecule-libvirt    # full cycle: ubuntu2404, debian13, rocky9 (KVM/libvirt)
make molecule-docker     # full cycle: geerlingguy ubuntu2404, ubuntu2604, rocky9 containers
```

The libvirt (default) scenario needs vagrant + the `vagrant-libvirt` plugin
and KVM available locally; see `molecule/default/INSTALL.rst`. The docker
scenario is what GitHub Actions runs (no KVM on runners). The `conda update
--all` step is skipped in the docker scenario for CI speed; the installer
path itself is validated end-to-end there.

CI/CD
-----

`.github/workflows/ci.yml` lints (yamllint + ansible-lint, via the Poetry env)
and runs the docker molecule scenario on pushes to master/develop and PRs.
`.github/workflows/release.yml` imports the role into Ansible Galaxy on
version tags and refreshes the legacy `sa-python-anaconda` galaxy name —
it needs the `GALAXY_API_KEY` repository secret (sync with `make galaxy-secret`).

Credits:

 conda module for python:  https://github.com/UDST/ansible-conda , see License for module under library/License.txt


Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html
