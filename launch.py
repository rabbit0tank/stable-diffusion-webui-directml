from modules import launch_utils
import os
import subprocess
import sys

args = launch_utils.args
python = launch_utils.python
git = launch_utils.git
index_url = launch_utils.index_url
dir_repos = launch_utils.dir_repos

commit_hash = launch_utils.commit_hash
git_tag = launch_utils.git_tag

run = launch_utils.run
is_installed = launch_utils.is_installed
repo_dir = launch_utils.repo_dir

run_pip = launch_utils.run_pip
check_run_python = launch_utils.check_run_python
git_clone = launch_utils.git_clone
git_pull_recursive = launch_utils.git_pull_recursive
list_extensions = launch_utils.list_extensions
run_extension_installer = launch_utils.run_extension_installer
prepare_environment = launch_utils.prepare_environment
configure_for_tests = launch_utils.configure_for_tests
start = launch_utils.start

def fix_stable_diffusion_repo():
    """自动修复失效的 Stable Diffusion 仓库"""
    repo_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "repositories", "stable-diffusion-stability-ai")
    target_url = "https://github.com/CompVis/stable-diffusion.git"
    
    # 如果文件夹不存在，或者存在但没有 .git 文件夹（说明克隆失败或为空）
    if not os.path.exists(repo_dir) or not os.path.exists(os.path.join(repo_dir, ".git")):
        print("\n" + "="*50)
        print("检测到 Stable Diffusion 仓库缺失或损坏。")
        print("正在自动尝试从备用源 (CompVis) 克隆...")
        print("="*50 + "\n")
        
        if os.path.exists(repo_dir):
            import shutil
            shutil.rmtree(repo_dir) # 清理坏掉的文件夹
            
        os.makedirs(os.path.dirname(repo_dir), exist_ok=True)
        
        try:
            # 使用系统的 git 命令
            subprocess.run(["git", "clone", "--config", "core.filemode=false", target_url, repo_dir], check=True)
            print(f"\n✅ 成功克隆到 {repo_dir}")
        except subprocess.CalledProcessError:
            print("\n❌ 自动克隆失败。请检查网络连接或手动运行以下命令：")
            print(f'git clone https://github.com/CompVis/stable-diffusion.git "{repo_dir}"')
            sys.exit(1)
    else:
        print("\n✅ Stable Diffusion 仓库已存在，跳过修复。")

def main():
    if args.dump_sysinfo:
        filename = launch_utils.dump_sysinfo()

        print(f"Sysinfo saved as {filename}. Exiting...")

        exit(0)

    launch_utils.startup_timer.record("initial startup")

    with launch_utils.startup_timer.subcategory("prepare environment"):
        if not args.skip_prepare_environment:
            fix_stable_diffusion_repo() 
            prepare_environment()

    if args.test_server:
        configure_for_tests()

    start()


if __name__ == "__main__":
    main()
