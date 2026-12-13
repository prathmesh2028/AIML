#!/bin/bash
# -----------------------------------------------------------------------------
# Practical 11: Address Book (Create, Insert, Delete, Exit)
# Features:
#   - Stores records as "ID|Name|Phone|Address" in addressbook.txt
#   - Rejects duplicate IDs on insert
#   - Deletes records by ID
# -----------------------------------------------------------------------------

DB="addressbook.txt"

create_address_book() {
    : > "$DB"
    echo "Address book '$DB' created successfully."
}

insert_record() {
    if [ ! -f "$DB" ]; then
        echo "Address book does not exist. Please create it first (option a)."
        return
    fi

    read -r -p "Enter ID: " id
    
    if [ -z "$id" ]; then
        echo "Error: ID cannot be empty."
        return
    fi

    # Reject duplicate ID (exact field 1 match)
    if awk -F'|' -v id="$id" '$1 == id { found=1; exit } END { exit !found }' "$DB"; then
        echo "Error: Duplicate ID '$id' found. Record rejected."
        return
    fi

    read -r -p "Enter Name: " name
    read -r -p "Enter Phone: " phone
    read -r -p "Enter Address: " address

    echo "${id}|${name}|${phone}|${address}" >> "$DB"
    echo "Record inserted successfully."
}

delete_record() {
    if [ ! -f "$DB" ]; then
        echo "Address book does not exist. Please create it first (option a)."
        return
    fi

    if [ ! -s "$DB" ]; then
        echo "Address book is empty."
        return
    fi

    read -r -p "Enter ID to delete: " id
    if awk -F'|' -v id="$id" '$1 == id { found=1; exit } END { exit !found }' "$DB"; then
        awk -F'|' -v id="$id" '$1 != id' "$DB" > "${DB}.tmp" && mv "${DB}.tmp" "$DB"
        echo "Record with ID '$id' deleted successfully."
    else
        echo "Record with ID '$id' not found."
    fi
}

while true; do
    echo ""
    echo "===== Address Book Menu ====="
    echo "a) Create address book"
    echo "b) Insert a record"
    echo "c) Delete a record"
    echo "d) Exit"
    read -r -p "Enter your choice: " choice

    case "$choice" in
        a|A) create_address_book ;;
        b|B) insert_record ;;
        c|C) delete_record ;;
        d|D) echo "Exiting..."; exit 0 ;;
        *) echo "Invalid choice. Please enter a, b, c, or d." ;;
    esac
done
