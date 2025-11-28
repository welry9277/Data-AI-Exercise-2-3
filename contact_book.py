import os

class Contact:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number

    def __str__(self):
        return f"이름: {self.name}, 전화번호: {self.phone_number}"

contacts = {}
FILE_NAME = "contacts.txt"

def load_contacts():
    print("데이터 불러오는 중")
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) == 2:
                    name, phone = data
                    contacts[name] = Contact(name, phone)
        print("연락처 로드 완료!")
    except FileNotFoundError:
        print("저장된 파일이 없습니다. 새로운 연락처부를 시작합니다.")
    except Exception as e:
        print(f"파일을 읽는 중 오류가 발생했습니다: {e}")

def save_contacts():
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for contact in contacts.values():
                file.write(f"{contact.name},{contact.phone_number}\n")
        print("연락처가 contacts.txt파일에 저장되었습니다.")
    except Exception as e:
        print(f"저장 중 오류 발생: {e}")

def add_contact():
    name = input("이름을 입력하세요: ").strip()
    if name in contacts:
        print("이미 존재하는 이름입니다.")
        return
    phone = input("전화번호를 입력하세요: ").strip()
    contacts[name] = Contact(name, phone)
    print(f"'{name}'님이 추가되었습니다.")

def view_contacts():
    print("\n--- 연락처 목록 ---")
    if not contacts:
        print("저장된 연락처가 없습니다.")
    else:
        for contact in contacts.values():
            print(contact)
    print("-------------------")

def search_contact():
    name = input("검색할 이름을 입력하세요: ").strip()
    if name in contacts:
        print(f"\n[검색 결과] {contacts[name]}")
    else:
        print(f"'{name}'님을 찾을 수 없습니다.")

def main():
    load_contacts()
    
    while True:
        print("\n=== Menu ===")
        print("1. 연락처 추가 (Add)")
        print("2. 전체 보기 (View)")
        print("3. 검색 (Search)")
        print("4. 종료 및 저장 (Quit)")
        
        choice = input("메뉴를 선택하세요 (1-4 중 숫자 입력): ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            save_contacts()
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 입력입니다. 다시 선택해주세요.")

if __name__ == "__main__":
    main()