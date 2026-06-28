from get_files_info import get_files_info

def run_tests():
#    print(get_files_info("calculator", "."))  
#    print(get_files_info("calculator", "/bin"))
 #   print(get_files_info("calculator", "../"))
    print("Result for current directory:")
    print(get_files_info("calculator", "."))
    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print("Result for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))
    print("Result for '../' directory:")
    print(get_files_info("calculator", "../"))
    #print(get_files_info("calculator", "does_not_exist"))

if __name__ == "__main__":
    run_tests()
