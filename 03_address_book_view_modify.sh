#!/bin/bash
# -----------------------------------------------------------------------------
# Practical 3: Address Book (Create, View in Table Format, Modify by ID, Exit)
# Menu options match specification: a, b, e, f
# -----------------------------------------------------------------------------

DB="addressbook.txt"

create_address_book() {
    : > "$DB"
    echo "Address book '$DB' created successfully."
    read -r -p "Enter number of initial records to add (0 for empty): " count
    if [[ "$count" =~ ^[0-9]+$ ]] && [ "$count" -gt 0 ]; then
        for ((i = 1; i <= count; i++)); do
            echo "--- Record $i ---"
            while true; do
                read -r -p "Enter ID: " id
                if [ -z "$id" ]; then
                    echo "ID cannot be empty."
                elif awk -F'|' -v id="$id" '$1 == id { found=1; exit } END { exit !found }' "$DB"; then
                    echo "Duplicate ID '$id'. Please enter a unique ID."
                else
                    break
                fi
            done
            read -r -p "Enter Name: " name
            read -r -p "Enter Phone: " phone
            read -r -p "Enter Address: " address
            echo "${id}|${name}|${phone}|${address}" >> "$DB"
        done
        echo "$count record(s) added."
    fi
}

view_address_book() {
    if [ ! -f "$DB" ]; then
        echo "Address book does not exist. Please create it first (option a)."
        return
    fi

    if [ ! -s "$DB" ]; then
        echo "Address book is empty."
        return
    fi

    echo ""
    printf "+------------+----------------------+-----------------+----------------------+\n"
    printf "| %-10s | %-20s | %-15s | %-20s |\n" "ID" "Name" "Phone" "Address"
    printf "+------------+----------------------+-----------------+----------------------+\n"
    while IFS='|' read -r id name phone address; do
        printf "| %-10s | %-20s | %-15s | %-20s |\n" "$id" "$name" "$phone" "$address"
    done < "$DB"
    printf "+------------+----------------------+-----------------+----------------------+\n"
}

modify_record() {
    if [ ! -f "$DB" ]; then
        echo "Address book does not exist. Please create it first (option a)."
        return
    fi

    if [ ! -s "$DB" ]; then
        echo "Address book is empty."
        return
    fi

    read -r -p "Enter ID of record to modify: " id
    if ! awk -F'|' -v id="$id" '$1 == id { found=1; exit } END { exit !found }' "$DB"; then
        echo "Record with ID '$id' not found."
        return
    fi

    read -r -p "Enter new Name: " new_name
    read -r -p "Enter new Phone: " new_phone
    read -r -p "Enter new Address: " new_address

    awk -F'|' -v OFS='|' -v target="$id" -v n="$new_name" -v p="$new_phone" -v a="$new_address" '
        $1 == target { print target, n, p, a; next }
        { print }
    ' "$DB" > "${DB}.tmp" && mv "${DB}.tmp" "$DB"

    echo "Record with ID '$id' modified successfully."
}

while true; do
    echo ""
    echo "===== Address Book Menu ====="
    echo "a) Create address book"
    echo "b) View address book"
    echo "e) Modify a record"
    echo "f) Exit"
    read -r -p "Enter your choice: " choice

    case "$choice" in
        a|A) create_address_book ;;
        b|B) view_address_book ;;
        e|E) modify_record ;;
        f|F) echo "Exiting..."; exit 0 ;;
        *) echo "Invalid choice. Please enter a, b, e, or f." ;;
    esac
done
