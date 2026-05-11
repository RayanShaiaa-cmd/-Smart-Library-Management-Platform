from flask import Flask, render_template, jsonify, request
from models import Book, Member, LibraryService, _find_book, _find_member
import os
from datetime import datetime, timedelta

app = Flask(__name__)

# Helper to format response
def success(msg, data=None):
    return jsonify({"success": True, "message": msg, "data": data})

def error(msg):
    return jsonify({"success": False, "message": msg}), 400

@app.route('/')
def index():
    return render_template('index.html')

# --- Book Endpoints ---
@app.route('/api/books', methods=['GET'])
def get_books():
    return jsonify(Book.load_data())

@app.route('/api/books', methods=['POST'])
def add_book():
    data = request.json
    try:
        book = Book.create(
            title=data['title'],
            author=data['author'],
            category=data['category'],
            language=data['language'],
            pages=int(data['pages']),
            rating=float(data.get('rating', 0))
        )
        book.add_book()
        return success("Book added successfully")
    except Exception as e:
        return error(str(e))

@app.route('/api/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    try:
        Book.delete_book(book_id)
        return success("Book deleted successfully")
    except Exception as e:
        return error(str(e))

@app.route('/api/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    data = request.json
    try:
        Book.update_book(book_id, **data)
        return success("Book updated successfully")
    except Exception as e:
        return error(str(e))

# --- Member Endpoints ---
@app.route('/api/members', methods=['GET'])
def get_members():
    return jsonify(Member.load_members())

@app.route('/api/members', methods=['POST'])
def add_member():
    data = request.json
    try:
        member = Member.create(
            name=data['name'],
            email=data['email'],
            phone=data['phone'],
            password=data['password']
        )
        member.add_member()
        return success("Member added successfully")
    except Exception as e:
        return error(str(e))

@app.route('/api/members/<int:member_id>', methods=['DELETE'])
def delete_member(member_id):
    try:
        Member.delete_member(member_id)
        return success("Member deleted successfully")
    except Exception as e:
        return error(str(e))

# --- Library Operations ---
@app.route('/api/borrow', methods=['POST'])
def borrow_book():
    data = request.json
    try:
        member_dict = _find_member(int(data['member_id']))
        book_dict = _find_book(int(data['book_id']))
        
        if not member_dict or not book_dict:
            return error("Member or Book not found")
            
        member = Member.from_dict(member_dict)
        book = Book.from_dict(book_dict)
        
        # We need a return date. Default to 14 days from now.
        to_date = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")
        
        LibraryService.borrow_book(member, book, to_date)
        return success(f"Successfully borrowed {book.title}")
    except Exception as e:
        return error(str(e))

@app.route('/api/return', methods=['POST'])
def return_book():
    data = request.json
    try:
        member_dict = _find_member(int(data['member_id']))
        book_dict = _find_book(int(data['book_id']))
        
        if not member_dict or not book_dict:
            return error("Member or Book not found")
            
        member = Member.from_dict(member_dict)
        book = Book.from_dict(book_dict)
        
        LibraryService.return_book(member, book)
        return success(f"Successfully returned {book.title}")
    except Exception as e:
        return error(str(e))

@app.route('/api/records', methods=['GET'])
def get_records():
    return jsonify(LibraryService._load_records())

@app.route('/api/pay_fine', methods=['POST'])
def pay_fine():
    data = request.json
    try:
        member_dict = _find_member(int(data['member_id']))
        if not member_dict:
            return error("Member not found")
        member = Member.from_dict(member_dict)
        LibraryService.pay_fine(member, float(data['amount']))
        return success(f"Paid ${data['amount']}. New balance: ${member.fine_balance}")
    except Exception as e:
        return error(str(e))

@app.route('/api/stats', methods=['GET'])
def get_stats():
    books = Book.load_data()
    members = Member.load_members()
    records = LibraryService._load_records()
    return jsonify({
        "total_books": len(books),
        "available_books": len([b for b in books if b['Available']]),
        "total_members": len(members),
        "total_records": len(records)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
