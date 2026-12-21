import sys, os
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *

class Ubsim(CMakePackage, FnalGithubPackage):
    """MicroBooNE detector simulation and event-weighting modules."""

    homepage = "https://github.com/uboone/ubsim"
    url = "https://github.com/uboone/ubsim/archive/refs/tags/v10_20_05.tar.gz"
    git = "https://github.com/uboone/ubsim.git"

    license("Apache-2.0")

    version("develop", branch="develop")
    version("11.02.01", sha256="7abb15d65ebc924b63e1d2b4760a6b02accfd5433ea72e97d59c488c2a246f85")
    version("11.00.00", sha256="b80cdfee677f0c14e9c62c8637cc57c6d326e7fc67ea8d5be2b3e63668f2e6a4")
    version("10.32.00", sha256="96c7088f0b801859f47af1065be0906278b256b9612782fd6a4368e6fdac1201")
    version("10.27.00", sha256="44cd6da65ea5dd4a97af386ced7b832db606f5d82d84c150618dd38e73f5ae49")
    version("10.26.00", sha256="93291220b29bdaeae87b6bedebc2b7d93db83934684881c6c89c83fe1ea7754c")
    version("10.24.00", sha256="d78c43520610368d2fac01b06b97af9cf1f53b259734411417f1b7a4daa5102e")
    version("10.22.00", sha256="5ae06d627ac1b7f27769a26989bf03a39274dcf8e8619a77b0319e8136f4cf66")
    version("10.21.00", sha256="a14e61746188f9dca6892a9c4ce27f9d1d6af640e75dd0c2ee1f0b4c0c8e78e5") 
    version("10.20.05", sha256="07eed80f5e28b44decc30a402300a2f6af8d4328a36335ef2c89208dfc3201d3")

    depends_on("cmake@3.20:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cetmodules", type="build")
    depends_on("nufinder", type="build")
    depends_on("larfinder", type="build")

    depends_on("art", type=("build", "link", "run"))
    depends_on("art-root-io", type=("build", "link", "run"))
    depends_on("canvas", type=("build", "link", "run"))
    depends_on("cetlib", type=("build", "link", "run"))
    depends_on("cetlib-except", type=("build", "link", "run"))
    depends_on("dk2nudata", type=("build", "link", "run"))
    depends_on("geant4reweight", type=("build", "link", "run"))
    depends_on("genie", type=("build", "link", "run"))
    depends_on("ifdh-art", type=("build", "link", "run"))
    depends_on("larcore", type=("build", "link", "run"))
    depends_on("larcorealg", type=("build", "link", "run"))
    depends_on("larsim", type=("build", "link", "run"))
    depends_on("larwirecell", type=("build", "link", "run"))
    depends_on("libxml2", type=("build", "link", "run"))
    depends_on("log4cpp", type=("build", "link", "run"))
    depends_on("messagefacility", type=("build", "link", "run"))
    depends_on("nugen", type=("build", "link", "run"))
    depends_on("nurandom", type=("build", "link", "run"))
    depends_on("nusimdata", type=("build", "link", "run"))
    depends_on("nutools", type=("build", "link", "run"))
    depends_on("ppfx", type=("build", "link", "run"))
    depends_on("root", type=("build", "link", "run"))
    depends_on("ubevt", type=("build", "link", "run"))

    variant(
        "cxxstd",
        default="17",
        values=("14", "17", "20"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )

    def patch(self):
        filter_file("find_package\( larwirecell REQUIRED EXPORT \)",
                "find_package( larwirecell REQUIRED EXPORT )\nfind_package( jsonnet REQUIRED EXPORT )",
                "CMakeLists.txt" )

    @cmake_preset
    def cmake_args(self):
        args = [
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("CMAKE_MODULE_PATH", "%s/Modules;%s/Modules" %
                       (self.spec['nufinder'].prefix, self.spec['larfinder'].prefix)),
        ] 
        return args


    def url_for_version(self, version):
        return f"https://github.com/uboone/ubsim/archive/refs/tags/v{str(version).replace('.', '_')}.tar.gz"

    def setup_build_environment(self, env):
        print("Setting up ubsim build environment.", file=sys.stderr)
        prefix = Prefix(self.build_directory)
        env.prepend_path("FHICL_FILE_PATH", os.path.join(prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(prefix, "lib"))
        env.set("UBSIM_DIR", prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")

    def setup_run_environment(self, env):
        print("Setting up ubsim run environment.", file=sys.stderr)

        env.prepend_path("FHICL_FILE_PATH", os.path.join(self.prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.prefix, "lib"))
        env.set("UBSIM_DIR", self.prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
