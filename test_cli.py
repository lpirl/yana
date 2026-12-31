"""Command-line aliases should select the same plugin and arguments."""
import unittest

from lib.cli import Cli


class TestAliases(unittest.TestCase):
    def test_cat_is_an_alias_for_show(self):
        cli = Cli()
        show = cli.arg_parser.parse_args(['show', 'file.note'])
        cat = cli.arg_parser.parse_args(['cat', 'file.note'])
        self.assertEqual(cat, show)
        self.assertEqual(cat.subcommand, 'show')
        self.assertIn('show (cat)', cli.arg_parser.format_help())

    def test_other_commands_keep_their_name(self):
        cli = Cli()
        self.assertEqual(cli.arg_parser.parse_args(['list']).subcommand, 'list')
