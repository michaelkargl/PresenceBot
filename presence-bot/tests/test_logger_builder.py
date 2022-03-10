import unittest
from logging import Logger
from unittest.case import skip
from logger.logger_configurator import ILoggerConfigurator
from logger.logger_builder import LoggerBuilder
from exceptions.inconsistent_builder_state import InconsistentBuilderStateException
from unittest.mock import Mock

class TestLoggerBuilder(unittest.TestCase):
    _stdout_configurator: ILoggerConfigurator = None;
    _logger_builder: LoggerBuilder = None;
    _logger_result: Logger = None;
    _logger_can_build_result: bool = False;

    def test_build_returns_none_by_default(self):
        self._given_stdout_configurator();
        self._given_logger_builder();
        self._when_building_logger();
        self._then_logger_is_none();

    def test_build_returns_new_logger_after_reset(self):
        self._given_stdout_configurator();
        self._given_logger_builder();
        self._when_resetting_builder();
        self._when_building_logger();
        self._then_logger_is_defined();

    def test_configure_delegates_to_configurator(self):
        self._given_stdout_configurator();
        self._given_logger_builder();
        self._when_resetting_builder();
        self._when_configuring_stdout_logger();
        self._then_stdout_configurator_called();

    def test_configure_raises_exception_if_not_reset(self):
        self._given_stdout_configurator();
        self._given_logger_builder();
        with self.assertRaises(InconsistentBuilderStateException):
            self._when_configuring_stdout_logger();

    def test_is_reset_returns_false_by_default(self):
        self._given_stdout_configurator();
        self._given_logger_builder();
        self._when_checking_can_build();
        self.assertFalse(self._logger_can_build_result);

    def test_is_reset_is_true_after_reset(self):
        self._given_stdout_configurator();
        self._given_logger_builder();
        self._when_resetting_builder();
        self._when_checking_can_build();
        self.assertTrue(self._logger_can_build_result);

    def test_is_reset_is_false_after_build(self):
        self._given_stdout_configurator();
        self._given_logger_builder();
        self._when_resetting_builder();
        self._when_building_logger();
        self._when_checking_can_build();
        self.assertFalse(self._logger_can_build_result);

    def _given_stdout_configurator(self):
         self._stdout_configurator = Mock(spec=ILoggerConfigurator);

    def _given_logger_builder(self):
        self._logger_builder = LoggerBuilder(
            self._stdout_configurator
        );

    def _when_checking_can_build(self):
        self._logger_can_build_result = self._logger_builder.is_reset();
    
    def _when_resetting_builder(self):
        self._logger_builder.reset("test_logger");

    def _when_building_logger(self):
        self._logger_result = self._logger_builder.build();

    def _when_configuring_stdout_logger(self):
        self._logger_builder.configure_stdout();

    def _then_logger_is_none(self):
        self.assertIsNone(self._logger_result);

    def _then_logger_is_defined(self):
        self.assertIsInstance(self._logger_result, Logger);
        self.assertIsNotNone(self._logger_result);

    def _then_stdout_configurator_called(self):
        self._stdout_configurator.configure.assert_called_once();
