import sys, os
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *

class Ubraw(CMakePackage, FnalGithubPackage):
    """MicroBooNE raw data handling and DAQ input modules."""

    homepage = "https://github.com/uboone/ubraw"
    url = "https://github.com/uboone/ubraw/archive/refs/tags/v10_20_02.tar.gz"
    git = "https://github.com/uboone/ubraw.git"

    license("Apache-2.0")

    version("develop", branch="develop")
    version("11.02.01", sha256="9cf0f681b359d608ebe6d54bfc61047d3546f6f6040adb857d71053d38992b09")
    version("11.00.00", sha256="59c0a91bdb3b4582f1343505228f20afb71db4211fe4616d7155b0becabf5c2a")
    version("10.30.00", sha256="3f59fa0fdbd9d6b107c53d38f5273b3a00a404214f1e98b5314145cce9481b52")
    version("10.27.00", sha256="5f0e53e89aa8a846f42ba5fc3cf6244b55b3d3829d9ea26460800d55961d7e12")
    version("10.26.00", sha256="dfae01e66bb88930946800a77aa920316cbc0b252c5d794066df5394ff1c3304")
    version("10.24.00", sha256="71a51a98e2dd0101ba7303c9d8edb746a7aee2e60299538494f6e16d8d09bce3")
    version("10.22.00", sha256="e1b26e258d6bbd066d7a979809eb4947a8d2e08e7a47af9e5846c10d37bd8eeb")
    version("10.20.07", sha256="7969b979133d94b47bbe9a22faece6adad56b505348c714ee7d069e186b08650") 
    version("10.20.02", sha256="85647ddeedbe3ff444ca1477606d42f0823068312c05bb6126d2087202382a09")

    depends_on("cmake@3.20:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cetmodules", type="build")
    depends_on("nufinder", type="build")
    depends_on("larfinder", type="build")

    depends_on("art", type=("build", "link", "run"))
    depends_on("art-root-io", type=("build", "link", "run"))
    depends_on("boost", type=("build", "link", "run"))
    depends_on("curl", type=("build", "link", "run"))
    depends_on("fhicl-cpp", type=("build", "link", "run"))
    depends_on("ifdh-art", type=("build", "link", "run"))
    depends_on("lardata", type=("build", "link", "run"))
    depends_on("lardataobj", type=("build", "link", "run"))
    depends_on("larcore", type=("build", "link", "run"))
    depends_on("larcoreobj", type=("build", "link", "run"))
    depends_on("larevt", type=("build", "link", "run"))
    depends_on("libwda", type=("build", "link", "run"))
    depends_on("messagefacility", type=("build", "link", "run"))
    depends_on("postgresql", type=("build", "link", "run"))
    depends_on("root", type=("build", "link", "run"))
    depends_on("sqlite", type=("build", "link", "run"))
    depends_on("ubcore", type=("build", "link", "run"))
    depends_on("uboonedaq-datatypes", type=("build", "link", "run"))

    variant(
        "cxxstd",
        default="17",
        values=("14", "17", "20"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )

    def patch(self):
        filter_file("find_package\( uboonedaq_datatypes REQUIRED EXPORT \)",
                "find_package( OpenMP REQUIRED )\nfind_package( uboonedaq_datatypes REQUIRED EXPORT )",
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
        return f"https://github.com/uboone/ubraw/archive/refs/tags/v{str(version).replace('.', '_')}.tar.gz"

    def setup_build_environment(self, env):
        print("Setting up ubraw build environment.", file=sys.stderr)
        prefix = Prefix(self.build_directory)
        env.prepend_path("FHICL_FILE_PATH", os.path.join(prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(prefix, "lib"))
        env.set("UBRAW_DIR", prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")

    def setup_run_environment(self, env):
        print("Setting up ubraw run environment.", file=sys.stderr)

        env.prepend_path("FHICL_FILE_PATH", os.path.join(self.prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.prefix, "lib"))
        env.set("UBRAW_DIR", self.prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
