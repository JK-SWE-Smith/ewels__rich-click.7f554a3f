from __future__ import annotations

import inspect
from typing import TYPE_CHECKING, Any, List, Optional, Union

import click


if TYPE_CHECKING:
    from rich.columns import Columns
    from rich.style import StyleType

    from rich_click.rich_context import RichContext
    from rich_click.rich_help_formatter import RichHelpFormatter
    from rich_click.rich_help_rendering import RichPanelRow
    from rich_click.rich_panel import RichOptionPanel


class RichParameter(click.Parameter):
    """
    A parameter to a command comes in two versions: they are either
    :class:`Option`\\s or :class:`Argument`\\s.  Other subclasses are currently
    not supported by design as some of the internals for parsing are
    intentionally not finalized.
    """

    def __init__(self, *args: Any, panel: Optional[Union[str, List[str]]]=
        None, help: Optional[str]=None, help_style: Optional['StyleType']=
        None, **kwargs: Any):
        """Create RichParameter instance."""
        self.panel = panel
        self.help = help
        self.help_style = help_style
        super().__init__(*args, **kwargs)

    def to_info_dict(self) -> dict[str, Any]:
        """
        Gather information that could be useful for a tool generating
        user-facing documentation.

        Use :meth:`click.Context.to_info_dict` to traverse the entire
        CLI structure.
        """
        info = super().to_info_dict()
        info["panel"] = self.panel
        info["help"] = self.help
        info["help_style"] = self.help_style
        return info

    def get_rich_help(self, ctx: 'RichContext', formatter: 'RichHelpFormatter'
        ) -> 'Columns':
        """Get the rich help text for this parameter."""
        from rich.columns import Columns
        from rich.text import Text
        
        help_text = self.help or ""
        if help_text:
            text = Text(help_text)
            if self.help_style:
                text.style = self.help_style
            return Columns([text], align="left", padding=(0, 1))
        return Columns([], padding=(0, 1))

    def get_rich_table_row(self, ctx: 'RichContext', formatter:
        'RichHelpFormatter', panel: Optional['RichOptionPanel']=None
        ) -> 'RichPanelRow':
        """Create a row for the rich table corresponding with this parameter."""
        from rich.console import Console
        from rich.text import Text
        
        # Get parameter names and metadata
        param_names = self.get_param_names()
        if not param_names:
            param_names = [""]
        
        # Build the primary name display
        primary_name = param_names[0]
        if isinstance(self, click.Option):
            prefix = self.prefixes[0] if self.prefixes else "-"
            name_str = f"{prefix}{primary_name}"
        else:
            name_str = primary_name
        
        # Get the type annotation for display
        type_str = ""
        if self.nargs == 1:
            type_str = str(self.type) if self.type else ""
        elif self.nargs > 1:
            type_str = f"{self.type} (nargs={self.nargs})"
        
        # Build help text
        help_items = []
        if self.help:
            help_items.append(self.help)
        if self.default and self.default != ():
            if callable(self.default):
                default_str = str(self.default())
            else:
                default_str = str(self.default)
            help_items.append(f"default: {default_str}")
        
        help_str = "  ".join(help_items) if help_items else ""
        
        # Create the row as a tuple (name, type, help)
        row = (name_str, type_str, help_str)
        
        # Return as RichPanelRow (tuple-like)
        return row


class RichArgument(RichParameter, click.Argument):
    """
    Arguments are positional parameters to a command.  They generally
    provide fewer features than options but can have infinite ``nargs``
    and are required by default.

    All parameters are passed onwards to the constructor of :class:`Parameter`.
    """


class RichOption(RichParameter, click.Option):
    """
    Options are usually optional values on the command line and
    have some extra features that arguments don't have.

    All other parameters are passed onwards to the parameter constructor.
    """
