import sys, os
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *

class Ubcrt(CMakePackage, FnalGithubPackage):
    """MicroBooNE CRT reconstruction and filtering modules."""

    homepage = "https://github.com/uboone/ubcrt"
    url = "https://github.com/uboone/ubcrt/archive/refs/tags/v10_20_05.tar.gz"
    git = "https://github.com/uboone/ubcrt.git"

    license("Apache-2.0")

    version("develop", branch="develop")
    version("11.02.01", sha256="7cbeea96e6c6f4e98c1962d69b92ca7b69509b70f6fcdb15396ce1ed269a5d71")
    version("11.00.00", sha256="57ebbe3e813b146ade447526aa87226547089641d8b72e3c239592c0c54cb7eb")
    version("10.32.00", sha256="49152cec3019537f1caa452cfadaa1be6e6821bb2f1066f1f342fc3bffecd5fe")
    version("10.27.00", sha256="050f994238a45b2253cabb6ad445aa72b48014c1bdad0f633f2892dd11bb30e1")
    version("10.26.00", sha256="259539f0ff3d7199557234daebc5e1065de51db61d1d9e1e5b69ae42d2a7e9e9")
    version("10.24.00", sha256="ba48142c4517fd8ca8d6771c0f35be0c73bcabb8b83589ef068f7f5d320fa8a7")
    version("10.22.00", sha256="5140b59121685298d2fc5cf0650fa2d8a9cd02804af662799881a1176987beda")
    version("10.21.00", sha256="5cbbde1da9e3d30ce859c7e06d0161811ed7046988b98efefe51420ca45fa7c2") 
    version("10.20.05", sha256="60f7c858a5d24964cebd6def29547fe8b8a2fd41d627cb5b0f2f219bd8cfc95a")

    depends_on("cmake@3.20:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cetmodules", type="build")
    depends_on("nufinder", type="build")
    depends_on("larfinder", type="build")

    depends_on("art", type=("build", "link", "run"))
    depends_on("art-root-io", type=("build", "link", "run"))
    depends_on("artdaq-core", type=("build", "link", "run"))
    depends_on("gallery", type=("build", "link", "run"))
    depends_on("ifdh-art", type=("build", "link", "run"))
    depends_on("larcore", type=("build", "link", "run"))
    depends_on("larcorealg", type=("build", "link", "run"))
    depends_on("lardata", type=("build", "link", "run"))
    depends_on("lardataobj", type=("build", "link", "run"))
    depends_on("larevt", type=("build", "link", "run"))
    depends_on("larpandora", type=("build", "link", "run"))
    depends_on("messagefacility", type=("build", "link", "run"))
    depends_on("nurandom", type=("build", "link", "run"))
    depends_on("nusimdata", type=("build", "link", "run"))
    depends_on("root", type=("build", "link", "run"))
    depends_on("ubevt", type=("build", "link", "run"))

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
        return f"https://github.com/uboone/ubcrt/archive/refs/tags/v{str(version).replace('.', '_')}.tar.gz"

    def setup_build_environment(self, env):
        print("Setting up ubcrt build environment.", file=sys.stderr)
        prefix = Prefix(self.build_directory)
        env.prepend_path("FHICL_FILE_PATH", os.path.join(prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(prefix, "lib"))
        env.set("UBCRT_DIR", prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")

    def setup_run_environment(self, env):
        print("Setting up ubcrt run environment.", file=sys.stderr)

        env.prepend_path("FHICL_FILE_PATH", os.path.join(self.prefix, "job"))
        env.prepend_path("CET_PLUGIN_PATH", os.path.join(self.prefix, "lib"))
        env.prepend_path("LD_LIBRARY_PATH", os.path.join(self.prefix, "lib"))
        env.set("UBCRT_DIR", self.prefix)

        env.prune_duplicate_paths("FHICL_FILE_PATH")
