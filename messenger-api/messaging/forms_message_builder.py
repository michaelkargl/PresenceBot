import json
from typing import Dict, List
from messaging.message_builder import IMessageBuilder

json_str = str

"""quationId: str; answer{i}: str"""
FormsAnswer = Dict[str, str];
FormsPayload = Dict[str, json_str];


class FormsMessageBuilder(IMessageBuilder[str]):
    _answers: List[FormsAnswer] = [];

    def __buildFormsAnswer(self, questionId: str, answer: str, answerPosition1: int) -> FormsAnswer: 
        return {
            "questionId": questionId,
            f"answer{answerPosition1}": answer
        }

    def __buildAnswersPayload(self, answers: List[FormsAnswer]) -> FormsPayload:
        return { "answers": json.dumps(answers) };

    def __replaceAnswer(self, answerPosition1: int, answer: FormsAnswer):
        answerIndex = answerPosition1 - 1;
        if answerIndex <= len(self._answers):
            self._answers[answerIndex] = answer;

    def addAnswer(self, questionId: str, answer: str, answerPosition1 = 1): 
        formsAnswer = self.__buildFormsAnswer(questionId, answer, answerPosition1);

        if len(self._answers) == 0:
            self._answers.append(formsAnswer);
            return;

        self.__replaceAnswer(answerPosition1, formsAnswer);

    def build(self) -> json_str:
        answers = self.__buildAnswersPayload(self._answers);
        return json.dumps(answers);
