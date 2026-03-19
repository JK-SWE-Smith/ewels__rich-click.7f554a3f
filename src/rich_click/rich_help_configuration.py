from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from types import ModuleType
from typing import TYPE_CHECKING, Any, Dict, List, Literal, Optional, Tuple, TypeVar, Union

from rich_click.rich_click_theme import RichClickTheme, get_theme
from rich_click.utils import CommandGroupDict, OptionGroupDict, notset, truthy


if TYPE_CHECKING:  # pragma: no cover
    from rich.align import AlignMethod
    from rich.box import Box
    from rich.highlighter import Highlighter
    from rich.padding import PaddingDimensions
    from rich.style import StyleType
    from rich.text import Text

T = TypeVar("T", bound="RichHelpConfiguration")

OptionColumnType = Literal[
    "required",
    "opt_primary",
    "opt_secondary",
    "opt_long",
    "opt_short",
    "opt_all",
    "opt_all_metavar",
    "opt_long_metavar",
    "metavar",
    "metavar_short",
    "help",
    # "default",
    # "envvar",
]

CommandColumnType = Literal["name", "aliases", "name_with_aliases", "help"]

OptionHelpSectionType = Literal[
    "help", "required", "envvar", "default", "range", "metavar", "metavar_short", "deprecated"
]

CommandHelpSectionType = Literal["aliases", "help", "deprecated"]

ColumnType = Union[OptionColumnType, CommandColumnType, str]


class FromTheme(object):
    """Sentinel value for unset config options."""

    def __init__(self, default: str) -> None:
        """Initialize a default."""
        self.default = default

    def __repr__(self) -> str:
        return "FromTheme"

    def get_default(self, key: str) -> Any:
        """Get the default value from the default theme."""
        from rich_click.rich_click_theme import get_theme

        theme = get_theme(self.default)
        return theme.styles[key]


FROM_THEME: Any = FromTheme(default="default-box")


def force_terminal_default() -> Optional[bool]:
    """Use as the default factory for `force_terminal`."""
    env_vars = ["FORCE_COLOR", "PY_COLORS", "GITHUB_ACTIONS"]
    for env_var in env_vars:
        if env_var in os.environ:
            return truthy(os.getenv(env_var))
    else:
        return None


def terminal_width_default() -> Optional[int]:
    """Use as the default factory for `width` and `max_width`."""
    width = os.getenv("TERMINAL_WIDTH")
    if width:
        try:
            return int(width)
        except ValueError:
            import warnings

            warnings.warn(
                "Environment variable `TERMINAL_WIDTH` cannot be cast to an integer.", UserWarning, stacklevel=2
            )
            return None
    return None


@dataclass
class RichHelpConfiguration:
    """
    Rich Help Configuration class.

    When merging multiple RichHelpConfigurations together, user-defined values always
    take precedence over the class's defaults. When there are multiple user-defined values
    for a given field, the right-most field is used.
    """
    theme: Optional[Union[str, RichClickTheme]] = field(default=None)
    enable_theme_env_var: bool = field(default=True)
    style_option: 'StyleType' = field(default=FROM_THEME)
    style_option_negative: Optional['StyleType'] = field(default=FROM_THEME)
    style_argument: 'StyleType' = field(default=FROM_THEME)
    style_command: 'StyleType' = field(default=FROM_THEME)
    style_command_aliases: 'StyleType' = field(default=FROM_THEME)
    style_switch: 'StyleType' = field(default=FROM_THEME)
    style_switch_negative: Optional['StyleType'] = field(default=FROM_THEME)
    style_metavar: 'StyleType' = field(default=FROM_THEME)
    style_metavar_append: 'StyleType' = field(default=FROM_THEME)
    style_metavar_separator: 'StyleType' = field(default=FROM_THEME)
    style_range_append: 'StyleType' = field(default=FROM_THEME)
    style_header_text: 'StyleType' = field(default=FROM_THEME)
    style_epilog_text: 'StyleType' = field(default=FROM_THEME)
    style_footer_text: 'StyleType' = field(default=FROM_THEME)
    style_usage: 'StyleType' = field(default=FROM_THEME)
    style_usage_command: 'StyleType' = field(default=FROM_THEME)
    style_usage_separator: 'StyleType' = field(default=FROM_THEME)
    style_deprecated: 'StyleType' = field(default=FROM_THEME)
    style_helptext_first_line: 'StyleType' = field(default=FROM_THEME)
    style_helptext: 'StyleType' = field(default=FROM_THEME)
    style_helptext_aliases: Optional['StyleType'] = field(default=None)
    style_option_help: 'StyleType' = field(default=FROM_THEME)
    style_command_help: 'StyleType' = field(default=FROM_THEME)
    style_option_default: 'StyleType' = field(default=FROM_THEME)
    style_option_envvar: 'StyleType' = field(default=FROM_THEME)
    style_required_short: 'StyleType' = field(default=FROM_THEME)
    style_required_long: 'StyleType' = field(default=FROM_THEME)
    style_options_panel_border: 'StyleType' = field(default=FROM_THEME)
    style_options_panel_box: Optional[Union[str, 'Box']] = field(default=
        FROM_THEME)
    style_options_panel_help_style: 'StyleType' = field(default=FROM_THEME)
    style_options_panel_title_style: 'StyleType' = field(default=FROM_THEME)
    style_options_panel_padding: 'PaddingDimensions' = field(default=FROM_THEME
        )
    style_options_panel_style: 'StyleType' = field(default=FROM_THEME)
    align_options_panel: 'AlignMethod' = field(default='left')
    style_options_table_show_lines: bool = field(default=False)
    style_options_table_leading: int = field(default=0)
    style_options_table_pad_edge: bool = field(default=False)
    style_options_table_padding: 'PaddingDimensions' = field(default_factory
        =lambda : (0, 1))
    style_options_table_expand: bool = field(default=FROM_THEME)
    style_options_table_box: Optional[Union[str, 'Box']] = field(default=
        FROM_THEME)
    style_options_table_row_styles: Optional[List['StyleType']] = field(default
        =None)
    style_options_table_border_style: Optional['StyleType'] = field(default
        =FROM_THEME)
    style_commands_panel_border: 'StyleType' = field(default=FROM_THEME)
    panel_inline_help_in_title: bool = field(default=FROM_THEME)
    panel_inline_help_delimiter: str = field(default=FROM_THEME)
    style_commands_panel_box: Optional[Union[str, 'Box']] = field(default=
        FROM_THEME)
    style_commands_panel_help_style: 'StyleType' = field(default=FROM_THEME)
    style_commands_panel_title_style: 'StyleType' = field(default=FROM_THEME)
    style_commands_panel_padding: 'PaddingDimensions' = field(default=
        FROM_THEME)
    style_commands_panel_style: 'StyleType' = field(default=FROM_THEME)
    align_commands_panel: 'AlignMethod' = field(default='left')
    style_commands_table_show_lines: bool = field(default=False)
    style_commands_table_leading: int = field(default=0)
    style_commands_table_pad_edge: bool = field(default=False)
    style_commands_table_padding: 'PaddingDimensions' = field(default_factory
        =lambda : (0, 1))
    style_commands_table_expand: bool = field(default=FROM_THEME)
    style_commands_table_box: Optional[Union[str, 'Box']] = field(default=
        FROM_THEME)
    style_commands_table_row_styles: Optional[List['StyleType']] = field(
        default=None)
    style_commands_table_border_style: Optional['StyleType'] = field(default
        =FROM_THEME)
    style_commands_table_column_width_ratio: Optional[Union[Tuple[None,
        None], Tuple[int, int]]] = field(default_factory=lambda : (None, None))
    style_errors_panel_border: 'StyleType' = field(default=FROM_THEME)
    style_errors_panel_box: Optional[Union[str, 'Box']] = field(default=
        FROM_THEME)
    align_errors_panel: 'AlignMethod' = field(default='left')
    style_errors_suggestion: Optional['StyleType'] = field(default=None)
    style_errors_suggestion_command: Optional['StyleType'] = field(default=None
        )
    style_padding_errors: 'StyleType' = field(default=FROM_THEME)
    style_aborted: 'StyleType' = field(default='red')
    style_padding_usage: 'StyleType' = field(default=FROM_THEME)
    style_padding_helptext: 'StyleType' = field(default=FROM_THEME)
    style_padding_epilog: 'StyleType' = field(default=FROM_THEME)
    panel_title_padding: int = field(default=FROM_THEME)
    width: Optional[int] = field(default_factory=terminal_width_default)
    max_width: Optional[int] = field(default_factory=terminal_width_default)
    color_system: Optional[Literal['auto', 'standard', '256', 'truecolor',
        'windows']] = field(default='auto')
    force_terminal: Optional[bool] = field(default_factory=
        force_terminal_default)
    options_table_column_types: List[OptionColumnType] = field(default=
        FROM_THEME)
    commands_table_column_types: List[CommandColumnType] = field(default=
        FROM_THEME)
    options_table_help_sections: List[OptionHelpSectionType] = field(default
        =FROM_THEME)
    commands_table_help_sections: List[CommandHelpSectionType] = field(default
        =FROM_THEME)
    header_text: Optional[Union[str, 'Text']] = field(default=None)
    footer_text: Optional[Union[str, 'Text']] = field(default=None)
    panel_title_string: str = field(default=FROM_THEME)
    deprecated_string: str = field(default=FROM_THEME)
    deprecated_with_reason_string: str = field(default=FROM_THEME)
    default_string: str = field(default=FROM_THEME)
    envvar_string: str = field(default=FROM_THEME)
    required_short_string: str = field(default=FROM_THEME)
    required_long_string: str = field(default=FROM_THEME)
    range_string: str = field(default=FROM_THEME)
    append_metavars_help_string: str = field(default=FROM_THEME)
    append_range_help_string: str = field(default=FROM_THEME)
    helptext_aliases_string: str = field(default='Aliases: {}')
    arguments_panel_title: str = field(default='Arguments')
    options_panel_title: str = field(default='Options')
    commands_panel_title: str = field(default='Commands')
    errors_panel_title: str = field(default='Error')
    delimiter_comma: str = field(default=FROM_THEME)
    delimiter_slash: str = field(default=FROM_THEME)
    errors_suggestion: Optional[Union[str, 'Text']] = field(default=None)
    """Defaults to Try 'cmd -h' for help. Set to False to disable."""
    errors_epilogue: Optional[Union[str, 'Text']] = field(default=None)
    aborted_text: str = field(default='Aborted.')
    padding_header_text: 'PaddingDimensions' = field(default=FROM_THEME)
    padding_usage: 'PaddingDimensions' = field(default=FROM_THEME)
    padding_helptext: 'PaddingDimensions' = field(default=FROM_THEME)
    padding_helptext_deprecated: 'PaddingDimensions' = field(default=0)
    padding_helptext_first_line: 'PaddingDimensions' = field(default=0)
    padding_epilog: 'PaddingDimensions' = field(default=FROM_THEME)
    padding_footer_text: 'PaddingDimensions' = field(default=FROM_THEME)
    padding_errors_panel: 'PaddingDimensions' = field(default=(0, 0, 1, 0))
    padding_errors_suggestion: 'PaddingDimensions' = field(default=(0, 1, 0, 1)
        )
    padding_errors_epilogue: 'PaddingDimensions' = field(default=(0, 1, 1, 1))
    show_arguments: Optional[bool] = field(default=None)
    """Show positional arguments"""
    show_metavars_column: Optional[bool] = field(default=None)
    """Show a column with the option metavar (eg. INTEGER)"""
    commands_before_options: bool = field(default=False)
    """If set, the commands panel show above the options panel."""
    default_panels_first: bool = field(default=False)
    """If set, default panels appear before custom panels of the same type."""
    append_metavars_help: Optional[bool] = field(default=None)
    """Append metavar (eg. [TEXT]) after the help text"""
    group_arguments_options: bool = field(default=False)
    """Show arguments with options instead of in own panel"""
    option_envvar_first: Optional[bool] = field(default=None)
    """Show env vars before option help text instead of after"""
    text_markup: Literal['ansi', 'rich', 'markdown', None] = field(default=
        notset)
    """What engine to use to render the text. Default is 'ansi'."""
    text_kwargs: Optional[Dict[str, Any]] = field(default=None)
    """Additional kwargs to pass to Rich text rendering. Kwargs differ by text_markup chosen."""
    text_paragraph_linebreaks: Optional[Literal['\n', '\n\n']] = field(default
        =None)
    text_emojis: bool = field(default=notset)
    """If set, parse emoji codes and replace with actual emojis, e.g. :smiley_cat: -> 😺"""
    use_markdown: Optional[bool] = field(default=None)
    """Silently deprecated; use `text_markup` field instead."""
    use_markdown_emoji: Optional[bool] = field(default=None)
    """Silently deprecated; use `text_emojis` instead."""
    use_rich_markup: Optional[bool] = field(default=None)
    """Silently deprecated; use `text_markup` field instead."""
    command_groups: Dict[str, List[CommandGroupDict]] = field(default_factory
        =lambda : {})
    """Define sorted groups of panels to display subcommands"""
    option_groups: Dict[str, List[OptionGroupDict]] = field(default_factory
        =lambda : {})
    """Define sorted groups of panels to display options and arguments"""
    use_click_short_help: bool = field(default=False)
    """Use click's default function to truncate help text"""
    helptext_show_aliases: bool = field(default=True)
    highlighter: Optional['Highlighter'] = field(default=None, repr=False,
        compare=False)
    """(Deprecated) Rich regex highlighter for help highlighting"""
    highlighter_patterns: List[str] = field(default_factory=lambda : [
        '(^|[^\\w\\-])(?P<switch>-([^\\W0-9][\\w\\-]*\\w|[^\\W0-9]))',
        '(^|[^\\w\\-])(?P<option>--([^\\W0-9][\\w\\-]*\\w|[^\\W0-9]))',
        '(?P<metavar><[^>]+>)',
        '(?P<deprecated>\\(DEPRECATED(?:\\: .*?)?\\))$'])
    """Patterns to use with the option highlighter."""
    legacy_windows: Optional[bool] = field(default=None)

    def __post_init__(self) -> None:
        """Initialize the configuration after dataclass initialization."""
        import warnings

        # Handle deprecated highlighter field
        if self.highlighter is not None:
            warnings.warn(
                "highlighter is deprecated and will be removed in a future version.",
                DeprecationWarning,
                stacklevel=2,
            )

        # Handle deprecated use_markdown field
        if self.use_markdown is not None:
            warnings.warn(
                "use_markdown is deprecated, use text_markup='markdown' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            if isinstance(self.text_markup, type(notset)) or self.text_markup is notset:
                self.text_markup = 'markdown' if self.use_markdown else 'ansi'

        # Handle deprecated use_markdown_emoji field
        if self.use_markdown_emoji is not None:
            warnings.warn(
                "use_markdown_emoji is deprecated, use text_emojis instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            if isinstance(self.text_emojis, type(notset)) or self.text_emojis is notset:
                self.text_emojis = self.use_markdown_emoji

        # Handle deprecated use_rich_markup field
        if self.use_rich_markup is not None:
            warnings.warn(
                "use_rich_markup is deprecated, use text_markup='rich' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            if isinstance(self.text_markup, type(notset)) or self.text_markup is notset:
                self.text_markup = 'rich' if self.use_rich_markup else 'ansi'

    @classmethod
    def load_from_globals(cls, module: Optional[ModuleType] = None, **extra: Any
        ) -> 'RichHelpConfiguration':
        """
        Build a RichHelpConfiguration from globals in rich_click.rich_click.

        When building from globals, all fields are treated as having been set by the user,
        meaning they will overwrite other fields when "merged".
        """
        import warnings

        if module is None:
            try:
                import rich_click.rich_click as rich_click_module
                module = rich_click_module
            except ImportError:
                raise ImportError(
                    "Could not import rich_click.rich_click. "
                    "Please pass a module explicitly."
                )

        # Fields that should be read from globals
        config_fields = {
            'theme': 'RICH_HELP_THEME',
            'enable_theme_env_var': 'RICH_HELP_ENABLE_THEME_ENV_VAR',
            'style_option': 'RICH_HELP_STYLE_OPTION',
            'style_option_negative': 'RICH_HELP_STYLE_OPTION_NEGATIVE',
            'style_argument': 'RICH_HELP_STYLE_ARGUMENT',
            'style_command': 'RICH_HELP_STYLE_COMMAND',
            'style_command_aliases': 'RICH_HELP_STYLE_COMMAND_ALIASES',
            'style_switch': 'RICH_HELP_STYLE_SWITCH',
            'style_switch_negative': 'RICH_HELP_STYLE_SWITCH_NEGATIVE',
            'style_metavar': 'RICH_HELP_STYLE_METAVAR',
            'style_metavar_append': 'RICH_HELP_STYLE_METAVAR_APPEND',
            'style_metavar_separator': 'RICH_HELP_STYLE_METAVAR_SEPARATOR',
            'style_range_append': 'RICH_HELP_STYLE_RANGE_APPEND',
            'style_header_text': 'RICH_HELP_STYLE_HEADER_TEXT',
            'style_epilog_text': 'RICH_HELP_STYLE_EPILOG_TEXT',
            'style_footer_text': 'RICH_HELP_STYLE_FOOTER_TEXT',
            'style_usage': 'RICH_HELP_STYLE_USAGE',
            'style_usage_command': 'RICH_HELP_STYLE_USAGE_COMMAND',
            'style_usage_separator': 'RICH_HELP_STYLE_USAGE_SEPARATOR',
            'style_deprecated': 'RICH_HELP_STYLE_DEPRECATED',
            'style_helptext_first_line': 'RICH_HELP_STYLE_HELPTEXT_FIRST_LINE',
            'style_helptext': 'RICH_HELP_STYLE_HELPTEXT',
            'style_helptext_aliases': 'RICH_HELP_STYLE_HELPTEXT_ALIASES',
            'style_option_help': 'RICH_HELP_STYLE_OPTION_HELP',
            'style_command_help': 'RICH_HELP_STYLE_COMMAND_HELP',
            'style_option_default': 'RICH_HELP_STYLE_OPTION_DEFAULT',
            'style_option_envvar': 'RICH_HELP_STYLE_OPTION_ENVVAR',
            'style_required_short': 'RICH_HELP_STYLE_REQUIRED_SHORT',
            'style_required_long': 'RICH_HELP_STYLE_REQUIRED_LONG',
            'style_options_panel_border': 'RICH_HELP_STYLE_OPTIONS_PANEL_BORDER',
            'style_options_panel_box': 'RICH_HELP_STYLE_OPTIONS_PANEL_BOX',
            'style_options_panel_help_style': 'RICH_HELP_STYLE_OPTIONS_PANEL_HELP_STYLE',
            'style_options_panel_title_style': 'RICH_HELP_STYLE_OPTIONS_PANEL_TITLE_STYLE',
            'style_options_panel_padding': 'RICH_HELP_STYLE_OPTIONS_PANEL_PADDING',
            'style_options_panel_style': 'RICH_HELP_STYLE_OPTIONS_PANEL_STYLE',
            'align_options_panel': 'RICH_HELP_ALIGN_OPTIONS_PANEL',
            'style_options_table_show_lines': 'RICH_HELP_STYLE_OPTIONS_TABLE_SHOW_LINES',
            'style_options_table_leading': 'RICH_HELP_STYLE_OPTIONS_TABLE_LEADING',
            'style_options_table_pad_edge': 'RICH_HELP_STYLE_OPTIONS_TABLE_PAD_EDGE',
            'style_options_table_padding': 'RICH_HELP_STYLE_OPTIONS_TABLE_PADDING',
            'style_options_table_expand': 'RICH_HELP_STYLE_OPTIONS_TABLE_EXPAND',
            'style_options_table_box': 'RICH_HELP_STYLE_OPTIONS_TABLE_BOX',
            'style_options_table_row_styles': 'RICH_HELP_STYLE_OPTIONS_TABLE_ROW_STYLES',
            'style_options_table_border_style': 'RICH_HELP_STYLE_OPTIONS_TABLE_BORDER_STYLE',
            'style_commands_panel_border': 'RICH_HELP_STYLE_COMMANDS_PANEL_BORDER',
            'panel_inline_help_in_title': 'RICH_HELP_PANEL_INLINE_HELP_IN_TITLE',
            'panel_inline_help_delimiter': 'RICH_HELP_PANEL_INLINE_HELP_DELIMITER',
            'style_commands_panel_box': 'RICH_HELP_STYLE_COMMANDS_PANEL_BOX',
            'style_commands_panel_help_style': 'RICH_HELP_STYLE_COMMANDS_PANEL_HELP_STYLE',
            'style_commands_panel_title_style': 'RICH_HELP_STYLE_COMMANDS_PANEL_TITLE_STYLE',
            'style_commands_panel_padding': 'RICH_HELP_STYLE_COMMANDS_PANEL_PADDING',
            'style_commands_panel_style': 'RICH_HELP_STYLE_COMMANDS_PANEL_STYLE',
            'align_commands_panel': 'RICH_HELP_ALIGN_COMMANDS_PANEL',
            'style_commands_table_show_lines': 'RICH_HELP_STYLE_COMMANDS_TABLE_SHOW_LINES',
            'style_commands_table_leading': 'RICH_HELP_STYLE_COMMANDS_TABLE_LEADING',
            'style_commands_table_pad_edge': 'RICH_HELP_STYLE_COMMANDS_TABLE_PAD_EDGE',
            'style_commands_table_padding': 'RICH_HELP_STYLE_COMMANDS_TABLE_PADDING',
            'style_commands_table_expand': 'RICH_HELP_STYLE_COMMANDS_TABLE_EXPAND',
            'style_commands_table_box': 'RICH_HELP_STYLE_COMMANDS_TABLE_BOX',
            'style_commands_table_row_styles': 'RICH_HELP_STYLE_COMMANDS_TABLE_ROW_STYLES',
            'style_commands_table_border_style': 'RICH_HELP_STYLE_COMMANDS_TABLE_BORDER_STYLE',
            'style_commands_table_column_width_ratio': 'RICH_HELP_STYLE_COMMANDS_TABLE_COLUMN_WIDTH_RATIO',
            'style_errors_panel_border': 'RICH_HELP_STYLE_ERRORS_PANEL_BORDER',
            'style_errors_panel_box': 'RICH_HELP_STYLE_ERRORS_PANEL_BOX',
            'align_errors_panel': 'RICH_HELP_ALIGN_ERRORS_PANEL',
            'style_errors_suggestion': 'RICH_HELP_STYLE_ERRORS_SUGGESTION',
            'style_errors_suggestion_command': 'RICH_HELP_STYLE_ERRORS_SUGGESTION_COMMAND',
            'style_padding_errors': 'RICH_HELP_STYLE_PADDING_ERRORS',
            'style_aborted': 'RICH_HELP_STYLE_ABORTED',
            'style_padding_usage': 'RICH_HELP_STYLE_PADDING_USAGE',
            'style_padding_helptext': 'RICH_HELP_STYLE_PADDING_HELPTEXT',
            'style_padding_epilog': 'RICH_HELP_STYLE_PADDING_EPILOG',
            'panel_title_padding': 'RICH_HELP_PANEL_TITLE_PADDING',
            'width': 'RICH_HELP_WIDTH',
            'max_width': 'RICH_HELP_MAX_WIDTH',
            'color_system': 'RICH_HELP_COLOR_SYSTEM',
            'force_terminal': 'RICH_HELP_FORCE_TERMINAL',
            'options_table_column_types': 'RICH_HELP_OPTIONS_TABLE_COLUMN_TYPES',
            'commands_table_column_types': 'RICH_HELP_COMMANDS_TABLE_COLUMN_TYPES',
            'options_table_help_sections': 'RICH_HELP_OPTIONS_TABLE_HELP_SECTIONS',
            'commands_table_help_sections': 'RICH_HELP_COMMANDS_TABLE_HELP_SECTIONS',
            'header_text': 'RICH_HELP_HEADER_TEXT',
            'footer_text': 'RICH_HELP_FOOTER_TEXT',
            'panel_title_string': 'RICH_HELP_PANEL_TITLE_STRING',
            'deprecated_string': 'RICH_HELP_DEPRECATED_STRING',
            'deprecated_with_reason_string': 'RICH_HELP_DEPRECATED_WITH_REASON_STRING',
            'default_string': 'RICH_HELP_DEFAULT_STRING',
            'envvar_string': 'RICH_HELP_ENVVAR_STRING',
            'required_short_string': 'RICH_HELP_REQUIRED_SHORT_STRING',
            'required_long_string': 'RICH_HELP_REQUIRED_LONG_STRING',
            'range_string': 'RICH_HELP_RANGE_STRING',
            'append_metavars_help_string': 'RICH_HELP_APPEND_METAVARS_HELP_STRING',
            'append_range_help_string': 'RICH_HELP_APPEND_RANGE_HELP_STRING',
            'helptext_aliases_string': 'RICH_HELP_HELPTEXT_ALIASES_STRING',
            'arguments_panel_title': 'RICH_HELP_ARGUMENTS_PANEL_TITLE',
            'options_panel_title': 'RICH_HELP_OPTIONS_PANEL_TITLE',
            'commands_panel_title': 'RICH_HELP_COMMANDS_PANEL_TITLE',
            'errors_panel_title': 'RICH_HELP_ERRORS_PANEL_TITLE',
            'delimiter_comma': 'RICH_HELP_DELIMITER_COMMA',
            'delimiter_slash': 'RICH_HELP_DELIMITER_SLASH',
            'errors_suggestion': 'RICH_HELP_ERRORS_SUGGESTION',
            'errors_epilogue': 'RICH_HELP_ERRORS_EPILOGUE',
            'aborted_text': 'RICH_HELP_ABORTED_TEXT',
            'padding_header_text': 'RICH_HELP_PADDING_HEADER_TEXT',
            'padding_usage': 'RICH_HELP_PADDING_USAGE',
            'padding_helptext': 'RICH_HELP_PADDING_HELPTEXT',
            'padding_helptext_deprecated': 'RICH_HELP_PADDING_HELPTEXT_DEPRECATED',
            'padding_helptext_first_line': 'RICH_HELP_PADDING_HELPTEXT_FIRST_LINE',
            'padding_epilog': 'RICH_HELP_PADDING_EPILOG',
            'padding_footer_text': 'RICH_HELP_PADDING_FOOTER_TEXT',
            'padding_errors_panel': 'RICH_HELP_PADDING_ERRORS_PANEL',
            'padding_errors_suggestion': 'RICH_HELP_PADDING_ERRORS_SUGGESTION',
            'padding_errors_epilogue': 'RICH_HELP_PADDING_ERRORS_EPILOGUE',
            'show_arguments': 'RICH_HELP_SHOW_ARGUMENTS',
            'show_metavars_column': 'RICH_HELP_SHOW_METAVARS_COLUMN',
            'commands_before_options': 'RICH_HELP_COMMANDS_BEFORE_OPTIONS',
            'default_panels_first': 'RICH_HELP_DEFAULT_PANELS_FIRST',
            'append_metavars_help': 'RICH_HELP_APPEND_METAVARS_HELP',
            'group_arguments_options': 'RICH_HELP_GROUP_ARGUMENTS_OPTIONS',
            'option_envvar_first': 'RICH_HELP_OPTION_ENVVAR_FIRST',
            'text_markup': 'RICH_HELP_TEXT_MARKUP',
            'text_kwargs': 'RICH_HELP_TEXT_KWARGS',
            'text_paragraph_linebreaks': 'RICH_HELP_TEXT_PARAGRAPH_LINEBREAKS',
            'text_emojis': 'RICH_HELP_TEXT_EMOJIS',
            'use_markdown': 'RICH_HELP_USE_MARKDOWN',
            'use_markdown_emoji': 'RICH_HELP_USE_MARKDOWN_EMOJI',
            'use_rich_markup': 'RICH_HELP_USE_RICH_MARKUP',
            'command_groups': 'RICH_HELP_COMMAND_GROUPS',
            'option_groups': 'RICH_HELP_OPTION_GROUPS',
            'use_click_short_help': 'RICH_HELP_USE_CLICK_SHORT_HELP',
            'helptext_show_aliases': 'RICH_HELP_HELPTEXT_SHOW_ALIASES',
            'highlighter': 'RICH_HELP_HIGHLIGHTER',
            'highlighter_patterns': 'RICH_HELP_HIGHLIGHTER_PATTERNS',
            'legacy_windows': 'RICH_HELP_LEGACY_WINDOWS',
        }

        kwargs = {}
        for field_name, global_name in config_fields.items():
            if hasattr(module, global_name):
                value = getattr(module, global_name)
                # Only include if value is not None and not the default
                if value is not None:
                    kwargs[field_name] = value

        # Add extra kwargs
        kwargs.update(extra)

        return cls(**kwargs)

    def apply_theme(self, force_default: bool = False) -> None:
        """Apply the theme to the configuration, resolving FROM_THEME values."""
        theme = None

        # Get the theme object
        if self.theme is not None:
            if isinstance(self.theme, str):
                theme = get_theme(self.theme)
            elif isinstance(self.theme, RichClickTheme):
                theme = self.theme
        elif self.enable_theme_env_var:
            # Check for RICH_CLICK_THEME environment variable
            import os
            env_theme = os.environ.get('RICH_CLICK_THEME')
            if env_theme:
                theme = get_theme(env_theme)

        if theme is None:
            theme = get_theme("default-box")

        # Get all fields that might have FROM_THEME values
        from dataclasses import fields

        for f in fields(self):
            if f.default is FROM_THEME or f.default_factory is FROM_THEME:
                # This is a FROM_THEME field
                value = getattr(self, f.name)
                if isinstance(value, FromTheme):
                    if force_default:
                        setattr(self, f.name, value.get_default(f.name))
                    else:
                        # Get from theme styles
                        try:
                            theme_value = theme.styles.get(f.name)
                            if theme_value is not None:
                                setattr(self, f.name, theme_value)
                        except (KeyError, AttributeError):
                            # Fall back to default
                            setattr(self, f.name, value.get_default(f.name))

    def to_theme(self, **kwargs: Any) -> RichClickTheme:
        """Convert the configuration to a RichClickTheme."""
        # Build styles dict from configuration
        styles = {}

        from dataclasses import fields

        for f in fields(self):
            # Skip non-style fields
            if f.name.startswith(('show_', 'commands_', 'options_', 'helptext_',
                                   'use_', 'text_', 'group_', 'header_', 'footer_',
                                   'panel_', 'arguments_', 'errors_', 'aborted_',
                                   'width', 'max_width', 'color_system', 'force_',
                                   'legacy_', 'align_', 'default_', 'append_',
                                   'option_', 'command_', 'delimiter_', 'range_',
                                   'required_', 'envvar_', 'deprecated_', 'padding_',
                                   'highlighter')):
                continue

            value = getattr(self, f.name)
            if value is not None and not isinstance(value, FromTheme):
                styles[f.name] = value

        # Add any extra kwargs
        styles.update(kwargs)

        return RichClickTheme(styles=styles)

    def dump_to_globals(self, module: Optional[ModuleType] = None) -> None:
        """Dump the configuration to a module's globals."""
        if module is None:
            try:
                import rich_click.rich_click as rich_click_module
                module = rich_click_module
            except ImportError:
                raise ImportError(
                    "Could not import rich_click.rich_click. "
                    "Please pass a module explicitly."
                )

        # Map field names to global variable names
        global_names = {
            'theme': 'RICH_HELP_THEME',
            'enable_theme_env_var': 'RICH_HELP_ENABLE_THEME_ENV_VAR',
            'style_option': 'RICH_HELP_STYLE_OPTION',
            'style_option_negative': 'RICH_HELP_STYLE_OPTION_NEGATIVE',
            'style_argument': 'RICH_HELP_STYLE_ARGUMENT',
            'style_command': 'RICH_HELP_STYLE_COMMAND',
            'style_command_aliases': 'RICH_HELP_STYLE_COMMAND_ALIASES',
            'style_switch': 'RICH_HELP_STYLE_SWITCH',
            'style_switch_negative': 'RICH_HELP_STYLE_SWITCH_NEGATIVE',
            'style_metavar': 'RICH_HELP_STYLE_METAVAR',
            'style_metavar_append': 'RICH_HELP_STYLE_METAVAR_APPEND',
            'style_metavar_separator': 'RICH_HELP_STYLE_METAVAR_SEPARATOR',
            'style_range_append': 'RICH_HELP_STYLE_RANGE_APPEND',
            'style_header_text': 'RICH_HELP_STYLE_HEADER_TEXT',
            'style_epilog_text': 'RICH_HELP_STYLE_EPILOG_TEXT',
            'style_footer_text': 'RICH_HELP_STYLE_FOOTER_TEXT',
            'style_usage': 'RICH_HELP_STYLE_USAGE',
            'style_usage_command': 'RICH_HELP_STYLE_USAGE_COMMAND',
            'style_usage_separator': 'RICH_HELP_STYLE_USAGE_SEPARATOR',
            'style_deprecated': 'RICH_HELP_STYLE_DEPRECATED',
            'style_helptext_first_line': 'RICH_HELP_STYLE_HELPTEXT_FIRST_LINE',
            'style_helptext': 'RICH_HELP_STYLE_HELPTEXT',
            'style_helptext_aliases': 'RICH_HELP_STYLE_HELPTEXT_ALIASES',
            'style_option_help': 'RICH_HELP_STYLE_OPTION_HELP',
            'style_command_help': 'RICH_HELP_STYLE_COMMAND_HELP',
            'style_option_default': 'RICH_HELP_STYLE_OPTION_DEFAULT',
            'style_option_envvar': 'RICH_HELP_STYLE_OPTION_ENVVAR',
            'style_required_short': 'RICH_HELP_STYLE_REQUIRED_SHORT',
            'style_required_long': 'RICH_HELP_STYLE_REQUIRED_LONG',
            'style_options_panel_border': 'RICH_HELP_STYLE_OPTIONS_PANEL_BORDER',
            'style_options_panel_box': 'RICH_HELP_STYLE_OPTIONS_PANEL_BOX',
            'style_options_panel_help_style': 'RICH_HELP_STYLE_OPTIONS_PANEL_HELP_STYLE',
            'style_options_panel_title_style': 'RICH_HELP_STYLE_OPTIONS_PANEL_TITLE_STYLE',
            'style_options_panel_padding': 'RICH_HELP_STYLE_OPTIONS_PANEL_PADDING',
            'style_options_panel_style': 'RICH_HELP_STYLE_OPTIONS_PANEL_STYLE',
            'align_options_panel': 'RICH_HELP_ALIGN_OPTIONS_PANEL',
            'style_options_table_show_lines': 'RICH_HELP_STYLE_OPTIONS_TABLE_SHOW_LINES',
            'style_options_table_leading': 'RICH_HELP_STYLE_OPTIONS_TABLE_LEADING',
            'style_options_table_pad_edge': 'RICH_HELP_STYLE_OPTIONS_TABLE_PAD_EDGE',
            'style_options_table_padding': 'RICH_HELP_STYLE_OPTIONS_TABLE_PADDING',
            'style_options_table_expand': 'RICH_HELP_STYLE_OPTIONS_TABLE_EXPAND',
            'style_options_table_box': 'RICH_HELP_STYLE_OPTIONS_TABLE_BOX',
            'style_options_table_row_styles': 'RICH_HELP_STYLE_OPTIONS_TABLE_ROW_STYLES',
            'style_options_table_border_style': 'RICH_HELP_STYLE_OPTIONS_TABLE_BORDER_STYLE',
            'style_commands_panel_border': 'RICH_HELP_STYLE_COMMANDS_PANEL_BORDER',
            'panel_inline_help_in_title': 'RICH_HELP_PANEL_INLINE_HELP_IN_TITLE',
            'panel_inline_help_delimiter': 'RICH_HELP_PANEL_INLINE_HELP_DELIMITER',
            'style_commands_panel_box': 'RICH_HELP_STYLE_COMMANDS_PANEL_BOX',
            'style_commands_panel_help_style': 'RICH_HELP_STYLE_COMMANDS_PANEL_HELP_STYLE',
            'style_commands_panel_title_style': 'RICH_HELP_STYLE_COMMANDS_PANEL_TITLE_STYLE',
            'style_commands_panel_padding': 'RICH_HELP_STYLE_COMMANDS_PANEL_PADDING',
            'style_commands_panel_style': 'RICH_HELP_STYLE_COMMANDS_PANEL_STYLE',
            'align_commands_panel': 'RICH_HELP_ALIGN_COMMANDS_PANEL',
            'style_commands_table_show_lines': 'RICH_HELP_STYLE_COMMANDS_TABLE_SHOW_LINES',
            'style_commands_table_leading': 'RICH_HELP_STYLE_COMMANDS_TABLE_LEADING',
            'style_commands_table_pad_edge': 'RICH_HELP_STYLE_COMMANDS_TABLE_PAD_EDGE',
            'style_commands_table_padding': 'RICH_HELP_STYLE_COMMANDS_TABLE_PADDING',
            'style_commands_table_expand': 'RICH_HELP_STYLE_COMMANDS_TABLE_EXPAND',
            'style_commands_table_box': 'RICH_HELP_STYLE_COMMANDS_TABLE_BOX',
            'style_commands_table_row_styles': 'RICH_HELP_STYLE_COMMANDS_TABLE_ROW_STYLES',
            'style_commands_table_border_style': 'RICH_HELP_STYLE_COMMANDS_TABLE_BORDER_STYLE',
            'style_commands_table_column_width_ratio': 'RICH_HELP_STYLE_COMMANDS_TABLE_COLUMN_WIDTH_RATIO',
            'style_errors_panel_border': 'RICH_HELP_STYLE_ERRORS_PANEL_BORDER',
            'style_errors_panel_box': 'RICH_HELP_STYLE_ERRORS_PANEL_BOX',
            'align_errors_panel': 'RICH_HELP_ALIGN_ERRORS_PANEL',
            'style_errors_suggestion': 'RICH_HELP_STYLE_ERRORS_SUGGESTION',
            'style_errors_suggestion_command': 'RICH_HELP_STYLE_ERRORS_SUGGESTION_COMMAND',
            'style_padding_errors': 'RICH_HELP_STYLE_PADDING_ERRORS',
            'style_aborted': 'RICH_HELP_STYLE_ABORTED',
            'style_padding_usage': 'RICH_HELP_STYLE_PADDING_USAGE',
            'style_padding_helptext': 'RICH_HELP_STYLE_PADDING_HELPTEXT',
            'style_padding_epilog': 'RICH_HELP_STYLE_PADDING_EPILOG',
            'panel_title_padding': 'RICH_HELP_PANEL_TITLE_PADDING',
            'width': 'RICH_HELP_WIDTH',
            'max_width': 'RICH_HELP_MAX_WIDTH',
            'color_system': 'RICH_HELP_COLOR_SYSTEM',
            'force_terminal': 'RICH_HELP_FORCE_TERMINAL',
            'options_table_column_types': 'RICH_HELP_OPTIONS_TABLE_COLUMN_TYPES',
            'commands_table_column_types': 'RICH_HELP_COMMANDS_TABLE_COLUMN_TYPES',
            'options_table_help_sections': 'RICH_HELP_OPTIONS_TABLE_HELP_SECTIONS',
            'commands_table_help_sections': 'RICH_HELP_COMMANDS_TABLE_HELP_SECTIONS',
            'header_text': 'RICH_HELP_HEADER_TEXT',
            'footer_text': 'RICH_HELP_FOOTER_TEXT',
            'panel_title_string': 'RICH_HELP_PANEL_TITLE_STRING',
            'deprecated_string': 'RICH_HELP_DEPRECATED_STRING',
            'deprecated_with_reason_string': 'RICH_HELP_DEPRECATED_WITH_REASON_STRING',
            'default_string': 'RICH_HELP_DEFAULT_STRING',
            'envvar_string': 'RICH_HELP_ENVVAR_STRING',
            'required_short_string': 'RICH_HELP_REQUIRED_SHORT_STRING',
            'required_long_string': 'RICH_HELP_REQUIRED_LONG_STRING',
            'range_string': 'RICH_HELP_RANGE_STRING',
            'append_metavars_help_string': 'RICH_HELP_APPEND_METAVARS_HELP_STRING',
            'append_range_help_string': 'RICH_HELP_APPEND_RANGE_HELP_STRING',
            'helptext_aliases_string': 'RICH_HELP_HELPTEXT_ALIASES_STRING',
            'arguments_panel_title': 'RICH_HELP_ARGUMENTS_PANEL_TITLE',
            'options_panel_title': 'RICH_HELP_OPTIONS_PANEL_TITLE',
            'commands_panel_title': 'RICH_HELP_COMMANDS_PANEL_TITLE',
            'errors_panel_title': 'RICH_HELP_ERRORS_PANEL_TITLE',
            'delimiter_comma': 'RICH_HELP_DELIMITER_COMMA',
            'delimiter_slash': 'RICH_HELP_DELIMITER_SLASH',
            'errors_suggestion': 'RICH_HELP_ERRORS_SUGGESTION',
            'errors_epilogue': 'RICH_HELP_ERRORS_EPILOGUE',
            'aborted_text': 'RICH_HELP_ABORTED_TEXT',
            'padding_header_text': 'RICH_HELP_PADDING_HEADER_TEXT',
            'padding_usage': 'RICH_HELP_PADDING_USAGE',
            'padding_helptext': 'RICH_HELP_PADDING_HELPTEXT',
            'padding_helptext_deprecated': 'RICH_HELP_PADDING_HELPTEXT_DEPRECATED',
            'padding_helptext_first_line': 'RICH_HELP_PADDING_HELPTEXT_FIRST_LINE',
            'padding_epilog': 'RICH_HELP_PADDING_EPILOG',
            'padding_footer_text': 'RICH_HELP_PADDING_FOOTER_TEXT',
            'padding_errors_panel': 'RICH_HELP_PADDING_ERRORS_PANEL',
            'padding_errors_suggestion': 'RICH_HELP_PADDING_ERRORS_SUGGESTION',
            'padding_errors_epilogue': 'RICH_HELP_PADDING_ERRORS_EPILOGUE',
            'show_arguments': 'RICH_HELP_SHOW_ARGUMENTS',
            'show_metavars_column': 'RICH_HELP_SHOW_METAVARS_COLUMN',
            'commands_before_options': 'RICH_HELP_COMMANDS_BEFORE_OPTIONS',
            'default_panels_first': 'RICH_HELP_DEFAULT_PANELS_FIRST',
            'append_metavars_help': 'RICH_HELP_APPEND_METAVARS_HELP',
            'group_arguments_options': 'RICH_HELP_GROUP_ARGUMENTS_OPTIONS',
            'option_envvar_first': 'RICH_HELP_OPTION_ENVVAR_FIRST',
            'text_markup': 'RICH_HELP_TEXT_MARKUP',
            'text_kwargs': 'RICH_HELP_TEXT_KWARGS',
            'text_paragraph_linebreaks': 'RICH_HELP_TEXT_PARAGRAPH_LINEBREAKS',
            'text_emojis': 'RICH_HELP_TEXT_EMOJIS',
            'use_markdown': 'RICH_HELP_USE_MARKDOWN',
            'use_markdown_emoji': 'RICH_HELP_USE_MARKDOWN_EMOJI',
            'use_rich_markup': 'RICH_HELP_USE_RICH_MARKUP',
            'command_groups': 'RICH_HELP_COMMAND_GROUPS',
            'option_groups': 'RICH_HELP_OPTION_GROUPS',
            'use_click_short_help': 'RICH_HELP_USE_CLICK_SHORT_HELP',
            'helptext_show_aliases': 'RICH_HELP_HELPTEXT_SHOW_ALIASES',
            'highlighter': 'RICH_HELP_HIGHLIGHTER',
            'highlighter_patterns': 'RICH_HELP_HIGHLIGHTER_PATTERNS',
            'legacy_windows': 'RICH_HELP_LEGACY_WINDOWS',
        }

        for field_name, global_name in global_names.items():
            value = getattr(self, field_name)
            # Only set if value is not FROM_THEME and not the default
            if not isinstance(value, FromTheme):
                setattr(module, global_name, value)


def __getattr__(name: str) -> Any:
    if name == "OptionHighlighter":
        from rich.highlighter import RegexHighlighter

        class OptionHighlighter(RegexHighlighter):
            """Highlights our special options."""

            highlights = [
                r"(^|[^\w\-])(?P<switch>-([^\W0-9][\w\-]*\w|[^\W0-9]))",
                r"(^|[^\w\-])(?P<option>--([^\W0-9][\w\-]*\w|[^\W0-9]))",
                r"(?P<metavar><[^>]+>)",
            ]

        import warnings

        warnings.warn(
            "OptionHighlighter is deprecated and will be removed in a future version.",
            DeprecationWarning,
            stacklevel=2,
        )

        globals()["OptionHighlighter"] = OptionHighlighter

        return OptionHighlighter

    else:
        raise AttributeError
