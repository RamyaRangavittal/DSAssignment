class BugTracker:
    def __init__(self):
        self.bugs={}
    def add_bug(self,bug_id,description,severity):
        self.bugs[bug_id]= {"Description":description,
                            "severity":severity,
                            "status":"open"
        }
        print(f"Bug {bug_id} added successfully")

    def update_status(self,bug_id,new_status):
        if bug_id in self.bugs:
            self.bugs[bug_id] ["status"]= new_status
            print(f"Bug {bug_id} status updated to '{"new_status"}'")
        else:
         print("Bug ID not found")

    def list_all_bugs(self):
        print("\n------- Bug list--------")
        for bug_id,details in self.bugs.items():
            print(bug_id, details["description"],details["severity"],details["status"])
            
            print("----------------------------------------------------")

# main section
if __name__=="__main__":
 tracker= BugTracker()

 tracker.add_bug(101,"Login button is not working","High")
 tracker.add_bug(102,"Text overlap in home page","Medium")
 tracker.add_bug(103,"profile picture upload fails","Low")

 tracker.update_status(101,"In progress")
 tracker.update_status(102,"Closed")

 tracker.list_all_bugs()




    

