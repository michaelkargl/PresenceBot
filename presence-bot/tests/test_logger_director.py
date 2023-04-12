from logging import Logger
import unittest;
from unittest.mock import Mock
from logger.logger_builder import ILoggerBuilder
from logger.stdout_logger_factory import StdoutLoggerFactory

class TestLoggerDirector(unittest.TestCase):
    _logger_builder: ILoggerBuilder = None;
    _logger_director: StdoutLoggerFactory = None;
    _logger_result: Logger = None;

    def test_construction_builder_is_reset(self):
        self._given_logger_builder();
        self._given_logger_director();
        self._when_constructing_logger(TestLoggerDirector.__name__);
        self._then_logger_builder_is_reset(TestLoggerDirector.__name__);
    
    def test_construction_uses_builder(self):
        self._given_logger_builder();
        self._given_logger_director();
        self._when_constructing_logger(TestLoggerDirector.__name__);
        self._then_builds_using_logger_builder();
        
    def _given_logger_builder(self):
        self._logger_builder = Mock(spec=ILoggerBuilder);

    def _given_logger_director(self):
        self._logger_director = StdoutLoggerFactory(self._logger_builder);

    def _when_constructing_logger(self, logger_context: str):
        self._logger_result = self._logger_director.create(logger_context);

    def _then_logger_builder_is_reset(self, logger_context: str):
        self._logger_builder.reset.assert_called_once_with(logger_context);
    
    def _then_builds_using_logger_builder(self):
        self._logger_builder.build.assert_called_once();
    
