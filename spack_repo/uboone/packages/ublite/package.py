import sys, os
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *

class Ublite(CMakePackage, FnalGithubPackage):
    """MicroBooNE light reconstruction modules."""

    homepage = "https://github.com/uboone/ublite"
    url = "https://github.com/uboone/ublite/archive/refs/tags/v10_20_05.tar.gz"
    git = "https://github.com/uboone/ublite.git"

    license("Apache-2.0")

    version("develop", branch="develop")
    version("11.02.01", sha256="41111045e8d5509f880af1a45fbc47c1931fa8f930195807b2a0eb23f8f34d77")
    version("11.00.00", sha256="7021942d08032f01e438d61b55403d79a40032c398a12beda8aff3d36a927c5f")
    version("10.32.00", sha256="125a3cccf0ee158b98002e8d4cd232dfbb3ddc165fac381573a42ad0fa3c4edd")
    version("10.27.00", sha256="9b1ddd04c5df6e7d0b83f6ea7e64c803b6c39aea6748010bf5e820caba2be360")
    version("10.26.00", sha256="2efdda2e80c6836842eb854c313e6d21800f7009043834184b73caa7b9edb4d0")
    version("10.24.00", sha256="d5653a7d51df34a7253ab31ff69a6e4e3a90f34a12735123902c85f66d19e884")
    version("10.22.00", sha256="56da96a1d02c90b28b9718a9e9961738e6519938aca63cde9681d618794eeb0e")
    version("10.21.00", sha256="6cf5604f77cc51258859f0e84d4e47644ba147989e13c8d557ea8b737f201943") 
    version("10.20.05", sha256="626676fc396a3c97717374a2cec1de7de6a501f9a1ad7564e0e72c2228cf8b86")

    depends_on("cmake@3.20:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cetmodules", type="build")
    depends_on("nufinder", type="build")
    depends_on("larfinder", type="build")

    depends_on("larsim", type=("build", "link", "run"))
    depends_on("ubana", type=("build", "link", "run"))

    variant(
        "cxxstd",
        default="17",
        values=("14", "17", "20"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )

    @cmake_preset
    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("CMAKE_MODULE_PATH", "%s/Modules;%s/Modules" %
                       (self.spec['nufinder'].prefix, self.spec['larfinder'].prefix)),
        ] 
        return args


    def url_for_version(self, version):
        return f"https://github.com/uboone/ublite/archive/refs/tags/v{str(version).replace('.', '_')}.tar.gz"

    def setup_build_environment(self, env):
        print("Setting up ublite build environment.", file=sys.stderr)
        prefix = Prefix(self.build_directory)
        env.prepend_path("FHICL_FILE_PATH", os.path.join(prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(prefix, "lib"))
        env.set("UBLITE_DIR", prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")

    def setup_run_environment(self, env):
        print("Setting up ublite run environment.", file=sys.stderr)

        env.prepend_path("FHICL_FILE_PATH", os.path.join(self.prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.prefix, "lib"))
        env.set("UBLITE_DIR", self.prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
