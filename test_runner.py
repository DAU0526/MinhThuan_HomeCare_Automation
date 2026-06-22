"""
Main test runner script for QA Automation Framework
Supports running tests with various options
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path


class TestRunner:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.tests_dir = self.project_root / 'tests'
        self.results_dir = self.project_root / 'results'
        self.screenshots_dir = self.project_root / 'screenshots'

    def create_directories(self):
        """Create necessary directories"""
        os.makedirs(self.results_dir, exist_ok=True)
        os.makedirs(self.screenshots_dir, exist_ok=True)

    def run_all_tests(self, **kwargs):
        """Run all tests"""
        cmd = self._build_command(str(self.tests_dir), **kwargs)
        return self._execute_command(cmd)

    def run_specific_test(self, test_file, **kwargs):
        """Run specific test file"""
        test_path = self.tests_dir / test_file
        if not test_path.exists():
            print(f"Error: Test file not found: {test_path}")
            return False
        cmd = self._build_command(str(test_path), **kwargs)
        return self._execute_command(cmd)

    def run_by_tags(self, tags, **kwargs):
        """Run tests by tags"""
        kwargs['include'] = tags
        cmd = self._build_command(str(self.tests_dir), **kwargs)
        return self._execute_command(cmd)

    def run_parallel(self, processes=4, **kwargs):
        """Run tests in parallel"""
        cmd = [
            'pabot',
            f'--processes={processes}',
            f'--outputdir={self.results_dir}',
            '--screenshots=on_failure',
        ]
        cmd.extend(self._build_extra_args(**kwargs))
        cmd.append(str(self.tests_dir))
        return self._execute_command(cmd)

    def _build_command(self, test_path, **kwargs):
        """Build robot framework command"""
        cmd = [
            'robot',
            f'--outputdir={self.results_dir}',
            '--screenshots=on_failure',
        ]
        cmd.extend(self._build_extra_args(**kwargs))
        cmd.append(test_path)
        return cmd

    def _build_extra_args(self, **kwargs):
        """Build extra arguments for robot command"""
        args = []
        
        if kwargs.get('include'):
            args.extend(['--include', kwargs['include']])
        
        if kwargs.get('exclude'):
            args.extend(['--exclude', kwargs['exclude']])
        
        if kwargs.get('verbose'):
            args.extend(['--verbosity', 'TRACE'])
        
        if kwargs.get('headless'):
            args.extend(['--variable', 'HEADLESS:True'])
        
        if kwargs.get('wait_time'):
            args.extend(['--variable', f'WAIT_TIME:{kwargs["wait_time"]}'])
        
        return args

    def _execute_command(self, cmd):
        """Execute command and return result"""
        print(f"Executing: {' '.join(cmd)}\n")
        result = subprocess.run(cmd)
        return result.returncode == 0

    def print_results(self):
        """Print test results summary"""
        log_file = self.results_dir / 'log.html'
        report_file = self.results_dir / 'report.html'
        
        print("\n" + "="*50)
        print("TEST EXECUTION COMPLETED")
        print("="*50)
        
        if log_file.exists():
            print(f"\n📋 Detailed Log: {log_file}")
        if report_file.exists():
            print(f"📊 Test Report: {report_file}")
        
        print("\nOpen log.html in your browser to view results\n")


def main():
    parser = argparse.ArgumentParser(
        description='BTaskee QA Automation Test Runner',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python test_runner.py                          # Run all tests
  python test_runner.py -t 01_HomePage.robot     # Run specific test file
  python test_runner.py -T smoke                 # Run tests by tag
  python test_runner.py -p 4                     # Run tests in parallel
  python test_runner.py --verbose                # Run with verbose output
  python test_runner.py -T smoke --headless      # Run smoke tests headless
        """
    )
    
    parser.add_argument(
        '-t', '--test',
        help='Specific test file to run',
        type=str
    )
    
    parser.add_argument(
        '-T', '--tags',
        help='Run tests with specific tags',
        type=str
    )
    
    parser.add_argument(
        '-e', '--exclude',
        help='Exclude tests with specific tags',
        type=str
    )
    
    parser.add_argument(
        '-p', '--parallel',
        help='Run tests in parallel with N processes',
        type=int,
        metavar='N'
    )
    
    parser.add_argument(
        '--verbose',
        help='Run with verbose output',
        action='store_true'
    )
    
    parser.add_argument(
        '--headless',
        help='Run in headless mode (no browser UI)',
        action='store_true'
    )
    
    parser.add_argument(
        '-w', '--wait',
        help='Set wait time (seconds)',
        type=int,
        metavar='SECONDS'
    )
    
    args = parser.parse_args()
    
    runner = TestRunner()
    runner.create_directories()
    
    kwargs = {
        'verbose': args.verbose,
        'headless': args.headless,
    }
    
    if args.wait:
        kwargs['wait_time'] = args.wait
    
    if args.exclude:
        kwargs['exclude'] = args.exclude
    
    try:
        if args.parallel:
            success = runner.run_parallel(processes=args.parallel, **kwargs)
        elif args.test:
            success = runner.run_specific_test(args.test, **kwargs)
        elif args.tags:
            success = runner.run_by_tags(args.tags, **kwargs)
        else:
            success = runner.run_all_tests(**kwargs)
        
        runner.print_results()
        
        sys.exit(0 if success else 1)
    
    except KeyboardInterrupt:
        print("\n\nTest execution interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\nError: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
