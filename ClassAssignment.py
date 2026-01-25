class Test_Status:
    def __init__(self,Testcaseid,Status):
        self.Testcaseid=Testcaseid
        self.Status=Status

    def DisplayTestResults(self):
        print("Test Results are",self.Testcaseid,self.Status)

a=Test_Status("TC_001","pass")
b=Test_Status("TC_002","Fail")
a.DisplayTestResults()
b.DisplayTestResults()
