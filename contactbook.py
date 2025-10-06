contacts={}

def add_contact():
    name=input("Enter name:")
    number=input("Enter number:")
    contacts[name]=number
    print(f"{name} contact added successfully\n")
    
def view_contacts():
    if not contacts:
        print("No contacts available\n")
    else:
        print("--contact list--\n")
        for name,number in contacts.items():
            print(f"{name}:{number}")
        print()
    
def search_contact():
    name=input("Enter name:")
    if name in contacts:
        print(f"{name}:{contacts[name]}\n")
    else:
        print("Contact is not found.\n")
    
def delete_contact():
    name=input("Enter name")
    if name in contacts:
        del contacts[name]
        print(f"contact '{name}' deleted\n")
    else:
        print("contact not found\n")
def main():
    while True:
        print("1.Add contact\n")
        print("2.view contacts\n")
        print("3.search contact\n")
        print("4.delete contact\n")
        print("5.exit\n")
        choice=int(input("Enter your choice:"))

        if choice==1:
           add_contact()
        elif choice==2:
           view_contacts()
        elif choice==3:
             search_contact()
        elif choice==4:
             delete_contact()
        elif choice==5:
              print("Exiting contact book")
        else:
             print("Invalid choice .Try again!!\n")

main()    
    
        
        
    
        
    