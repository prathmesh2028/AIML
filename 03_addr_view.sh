#!/bin/bash
# Practical 3: Address Book (Create, View Table, Modify by ID, Exit)
# Note: Menu uses a, b, e, f as specified.

DB="addressbook.txt"

while true; do
    printf "\n--- Address Book ---\na) Create address book\nb) View address book\ne) Modify a record\nf) Exit\nChoice: "
    read -r ch
    case "$ch" in
        a|A)
            : > "$DB"
            read -r -p "How many initial records? (0 for empty): " n
            for ((i = 1; i <= n; i++)); do
                echo "--- Record $i ---"
                while true; do
                    read -r -p "ID: " id
                    [ -n "$id" ] && ! awk -F'|' -v id="$id" '$1==id{f=1;exit} END{exit !f}' "$DB" && break
                    echo "Invalid or duplicate ID. Try again."
                done
                read -r -p "Name: " name
                read -r -p "Phone: " phone
                read -r -p "Address: " addr
                echo "$id|$name|$phone|$addr" >> "$DB"
            done
            echo "Address book ready."
            ;;
        b|B)
            [ ! -s "$DB" ] && echo "Address book is empty or missing." && continue
            # Print formatted table using awk
            awk -F'|' '
                BEGIN {
                    printf "\n%-10s %-20s %-15s %-20s\n", "ID", "Name", "Phone", "Address"
                    print "-------------------------------------------------------------------"
                }
                { printf "%-10s %-20s %-15s %-20s\n", $1, $2, $3, $4 }
            ' "$DB"
            ;;
        e|E)
            [ ! -s "$DB" ] && echo "Address book is empty or missing." && continue
            read -r -p "Enter ID to modify: " id
            if awk -F'|' -v id="$id" '$1==id{f=1;exit} END{exit !f}' "$DB"; then
                read -r -p "New Name: " name
                read -r -p "New Phone: " phone
                read -r -p "New Address: " addr
                awk -F'|' -v OFS='|' -v id="$id" -v n="$name" -v p="$phone" -v a="$addr" \
                    '$1==id{$2=n;$3=p;$4=a} 1' "$DB" > tmp && mv tmp "$DB"
                echo "Record updated."
            else
                echo "ID '$id' not found."
            fi
            ;;
        f|F)
            exit 0
            ;;
        *)
            echo "Invalid choice."
            ;;
    esac
done
