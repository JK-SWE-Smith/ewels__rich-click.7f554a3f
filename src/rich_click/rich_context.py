from __future__ import annotations

from typing import TYPE_CHECKING, Any, Literal, Mapping, Optional, Type, Union

import click
from click.globals import get_current_context as click_get_current_context

from rich_click.rich_help_configuration import RichHelpConfiguration
from rich_click.rich_help_formatter import RichHelpFormatter


if TYPE_CHECKING:  # pragma: no cover
    from types import TracebackType

    from rich.console import Console


class RichContext(click.Context):
    """Click Context class endowed with Rich superpowers."""
    formatter_class: Type[RichHelpFormatter] = RichHelpFormatter
    console: Optional['Console'] = None
    export_console_as: Optional[Literal['html', 'svg', 'text']] = None
    errors_in_output_format: bool = False
    help_to_stderr: bool = False

    def __init__(self, *args: Any, rich_console: Optional['Console']=None,
        rich_help_config: Optional[Union[Mapping[str, Any],
        RichHelpConfiguration]]=None, export_console_as: Optional[Literal[
        'html', 'svg', 'text']]=None, errors_in_output_format: Optional[
        bool]=None, help_to_stderr: Optional[bool]=None, **kwargs: Any) ->None:
        """
        Create Rich Context instance.

        Args:
        ----
            *args: Args that get passed to click.Context.
            rich_console: Rich Console. Defaults to None.
            rich_help_config: Rich help configuration.  Defaults to None.
            export_console_as: Arg is passed to RichHelpFormatter().
            errors_in_output_format: Arg is passed to RichHelpFormatter().
            help_to_stderr: If set, help is printed to stderr.
            **kwargs: Kwargs that get passed to click.Context.

        """
        super().__init__(*args, **kwargs)
        self.rich_console = rich_console
        if isinstance(rich_help_config, RichHelpConfiguration):
            self.rich_help_config = rich_help_config
        else:
            self.rich_help_config = RichHelpConfiguration(**(rich_help_config or {}))
        if export_console_as is not None:
            self.export_console_as = export_console_as
        if errors_in_output_format is not None:
            self.errors_in_output_format = errors_in_output_format
        if help_to_stderr is not None:
            self.help_to_stderr = help_to_stderr

    def make_formatter(self, error_mode: bool=False) ->RichHelpFormatter:
        """Create the Rich Help Formatter."""
        return self.formatter_class(
            console=self.rich_console,
            rich_help_configuration=self.rich_help_config,
            export_console_as=self.export_console_as,
            errors_in_output_format=self.errors_in_output_format,
            error_mode=error_mode,
        )
    if TYPE_CHECKING:

        def __enter__(self) ->'RichContext':
            """TODO: Implement this function"""
            return self

        def __exit__(self, exc_type: Optional[Type[BaseException]],
            exc_value: Optional[BaseException], tb: Optional[TracebackType]
            ) ->None:
            """TODO: Implement this function"""
            super().__exit__(exc_type, exc_value, tb)


def get_current_context(silent: bool = False) -> Optional[RichContext]:
    """
    Return the current click context.  This can be used as a way to
    access the current context object from anywhere.  This is a more implicit
    alternative to the :func:`pass_context` decorator.  This function is
    primarily useful for helpers such as :func:`echo` which might be
    interested in changing its behavior based on the current context.

    To push the current context, :meth:`Context.scope` can be used.

    .. versionadded:: 5.0

    :param silent: if set to `True` the return value is `None` if no context
                   is available.  The default behavior is to raise a
                   :exc:`RuntimeError`.
    """
    return click_get_current_context(silent=silent)  # type: ignore[return-value]
