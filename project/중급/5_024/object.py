class MidExam:

    def __init__(self, s1, s2, s3):
        print('[MidExam] __init__')

        self.mid_kor_exam = s1
        self.mid_eng_exam = s2
        self.mid_mat_exam = s3

    def printScores(self):
        print(f'mid_kor_exam = {self.mid_kor_exam}')
        print(f'mid_eng_exam = {self.mid_eng_exam}')
        print(f'mid_mat_exam = {self.mid_mat_exam}')

class EndExam(MidExam):

    def __init__(self, s1, s2, s3, s4, s5, s6):
        print('[EndExam] __init__')

        super().__init__(s1, s2, s3)

        self.end_kor_score = s4
        self.end_eng_score = s5
        self.end_mat_score = s6

    def printScores(self):

        super().printScores()
        print(f'end_kor_score = {self.end_kor_score}')
        print(f'end_eng_score = {self.end_eng_score}')
        print(f'end_mat_score = {self.end_mat_score}')

    def getTotalScore(self):
        total = self.mid_kor_exam + self.mid_eng_exam + self.mid_mat_exam
        total += self.end_kor_score + self.end_eng_score + self.end_mat_score
        return total

    def getAverageScore(self):
        return self.getTotalScore() / 6


examScore = EndExam(80, 90, 40, 90, 95, 100)
examScore.printScores()
print(f'Total : {examScore.getTotalScore()}')
print(f'Average : {examScore.getAverageScore()}')



