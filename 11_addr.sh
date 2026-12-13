#!/bin/bash
# Practical 11: Address Book (Create, Insert, Delete, Exit)
# Format in file: ID|Name|Phone|Address

DB="addressbook.txt"

while true; do
    printf "\n--- Address Book ---\na) Create address book\nb) Insert a record\nc) Delete a record\nd) Exit\nChoice: "
    read -r ch
    case "$ch" in
        a|A)
            : > "$DB"  # Create or clear the address book file
            echo "Address book created."
            ;;
        b|B)
            [ ! -f "$DB" ] && echo "Create address book first (option a)." && continue
            read -r -p "ID: " id
            # Reject empty or duplicate ID (exact match on column 1)
            if [ -z "$id" ] || awk -F'|' -v id="$id" '$1==id{f=1;exit} END{exit !f}' "$DB"; then
                echo "Error: Empty or duplicate ID. Record rejected."
                continue
            fi
            read -r -p "Name: " name
            read -r -p "Phone: " phone
            read -r -p "Address: " addr
            echo "$id|$name|$phone|$addr" >> "$DB"
            echo "Record inserted."
            ;;
        c|C)
            [ ! -s "$DB" ] && echo "Address book is empty or missing." && continue
            read -r -p "Enter ID to delete: " id
            if awk -F'|' -v id="$id" '$1==id{f=1;exit} END{exit !f}' "$DB"; then
                awk -F'|' -v id="$id" '$1!=id' "$DB" > tmp && mv tmp "$DB"
                echo "Record deleted."
            else
                echo "ID '$id' not found."
            fi
            ;;
        d|D)
            exit 0
            ;;
        *)
            echo "Invalid choice."
            ;;
    esac
done
