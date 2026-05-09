"""Clone, build, and test all fleet repos."""
import subprocess, os, sys
from .manifest import FLEET_REPOS


class FleetRunner:
    def __init__(self, workdir='/tmp/fleet-ci'):
        self.workdir = workdir
        self.results = {}

    def clone_all(self):
        """Clone all fleet repos."""
        os.makedirs(self.workdir, exist_ok=True)
        for name, repo in FLEET_REPOS.items():
            target = os.path.join(self.workdir, name)
            if not os.path.exists(target):
                print(f"Cloning {name}...")
                subprocess.run(['git', 'clone', repo['url'], target], check=False)
            else:
                print(f"Skipping {name} (already cloned)")

    def build_all(self):
        """Build all repos."""
        for name, repo in FLEET_REPOS.items():
            target = os.path.join(self.workdir, name)
            if os.path.exists(target):
                print(f"Building {name}...")
                result = subprocess.run(
                    repo['build'], shell=True, cwd=target,
                    capture_output=True, timeout=300
                )
                self.results[name] = {
                    'build': 'pass' if result.returncode == 0 else 'fail',
                    'build_output': result.stdout.decode()[-500:],
                }
            else:
                print(f"Skipping {name} (not cloned)")
                self.results[name] = {'build': 'skip', 'build_output': ''}

    def test_all(self):
        """Test all repos."""
        for name, repo in FLEET_REPOS.items():
            target = os.path.join(self.workdir, name)
            if os.path.exists(target):
                print(f"Testing {name}...")
                result = subprocess.run(
                    repo['test'], shell=True, cwd=target,
                    capture_output=True, timeout=300
                )
                if name not in self.results:
                    self.results[name] = {}
                self.results[name]['test'] = 'pass' if result.returncode == 0 else 'fail'
                self.results[name]['test_output'] = result.stdout.decode()[-500:]
            else:
                if name not in self.results:
                    self.results[name] = {}
                self.results[name]['test'] = 'skip'

    def report(self) -> str:
        """Generate summary report."""
        lines = ["Fleet CI Report", "=" * 40]
        for name in sorted(self.results.keys()):
            r = self.results[name]
            build = r.get('build', 'skip')
            test = r.get('test', 'skip')
            icon = '✅' if build == 'pass' and test == 'pass' else '❌'
            lines.append(f"{icon} {name}: build={build} test={test}")
        return '\n'.join(lines)


def main():
    """CLI entry point."""
    args = sys.argv[1:]
    runner = FleetRunner()

    if not args or 'clone' in args:
        runner.clone_all()
    if not args or 'build' in args:
        runner.build_all()
    if not args or 'test' in args:
        runner.test_all()
    if not args or 'report' in args:
        print(runner.report())


if __name__ == '__main__':
    main()
