#!/bin/bash
# Practical 1: Address Book (Create, Insert, Delete, Exit)

#!/bin/bash

while true
do
    echo ""
    echo "------ ADDRESS BOOK ------"
    echo "1. Create Address Book"
    echo "2. Insert Record"
    echo "3. Delete Record"
    echo "4. View Address Book"
    echo "5. Modify Record"
    echo "6. Exit"

    echo "Enter your choice:"
    read ch

    case $ch in

    1)
        touch address.txt
        echo "Address Book Created Successfully!"
        ;;

    2)
        echo "Enter ID:"
        read id

        if grep -q "^$id " address.txt 2>/dev/null
        then
            echo "Duplicate ID! Record Already Exists."
        else
            echo "Enter Name:"
            read name

            echo "Enter Phone:"
            read phone

            echo "$id $name $phone" >> address.txt
            echo "Record Inserted Successfully!"
        fi
        ;;

    3)
        echo "Enter ID to delete:"
        read id

        if grep -q "^$id " address.txt 2>/dev/null
        then
            grep -v "^$id " address.txt > temp.txt
            mv temp.txt address.txt
            echo "Record Deleted Successfully!"
        else
            echo "Record Not Found!"
        fi
        ;;

    4)
        echo "------ ADDRESS BOOK RECORDS ------"

        if [ -s address.txt ]
        then
            printf "%-10s %-20s %-15s\n" "ID" "NAME" "PHONE"
            echo "---------------------------------------------"

            while read id name phone
            do
                printf "%-10s %-20s %-15s\n" "$id" "$name" "$phone"
            done < address.txt
        else
            echo "Address Book is Empty!"
        fi
        ;;

    5)
        echo "Enter ID to modify:"
        read id

        if grep -q "^$id " address.txt 2>/dev/null
        then
            echo "Enter New Name:"
            read name

            echo "Enter New Phone:"
            read phone

            grep -v "^$id " address.txt > temp.txt
            echo "$id $name $phone" >> temp.txt
            mv temp.txt address.txt

            echo "Record Modified Successfully!"
        else
            echo "Record Not Found!"
        fi
        ;;

    6)
        echo "Exiting Address Book..."
        exit
        ;;

    *)
        echo "Invalid Choice!"
        ;;

    esac
done

