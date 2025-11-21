
class Course:
      def __init__(self,grade,avg,tot) -> None:
            self.grade=grade
            self.average=avg
            self.total=tot
      @property      
      def __printscore__(self):
            print(f"grade:{self.grade}, avg:{self.average}, total: {self.total}" ) 


Result = Course("A", 95.32, 646)

print(Result.__printscore__)                