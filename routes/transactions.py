from flask import Blueprint,request,jsonify,session
from database import get_db_connection

transaction_bp=Blueprint("transaction",__name__)

@transaction_bp.route("/add_transaction",methods=["POST"])
def add_transaction():

    data=request.get_json()

    amount=data.get("amount")
    category=data.get("category")
    type=data.get("type")
    description=data.get("description")
    transaction_date=data.get("transaction_date")

    user_id=session["user_id"]

    connection=get_db_connection()
    cursor=connection.cursor()

    query="""
    INSERT INTO transactions (user_id,amount,category,type,description,transaction_date)
    VALUES (%s,%s,%s,%s,%s,%s)"""

    values=(user_id,amount,category,type,description,transaction_date)

    cursor.execute(query,values)

    connection.commit()

    cursor.close()
    connection.close()

    return jsonify({
        "message":"Transaction Added Successfully"
    })

@transaction_bp.route("/get_transactions")
def get_transactions():

    user_id=session.get("user_id")

    connection=get_db_connection()
    cursor=connection.cursor(dictionary=True)

    cursor.execute(
        """ SELECT * FROM transactions WHERE user_id=%s ORDER BY id DESC""",
        (user_id,)
    )
    transactions=cursor.fetchall()

    cursor.close()
    connection.close()

    return jsonify (transactions)

@transaction_bp.route("/delete_transaction/<int:id>",methods=["DELETE"])
def delete_transaction(id):

    connection=get_db_connection()
    cursor=connection.cursor()

    cursor.execute(
        "DELETE FROM transactions WHERE id=%s",
        (id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return jsonify({"message":"Transaction deleted"})

@transaction_bp.route("/get_transaction/<int:id>")
def get_transaction(id):

    connection=get_db_connection()
    cursor=connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM transactions WHERE id=%s",
        (id,)
    )
    transaction=cursor.fetchone()

    cursor.close()
    connection.close()
    return jsonify(transaction)

@transaction_bp.route("/update_transaction/<int:id>",methods=["PUT"])
def update_transaction(id):

    data=request.get_json()

    amount=data.get("amount")
    category=data.get("category")
    type=data.get("type")
    description=data.get("description")
    transaction_date=data.get("transaction_date")

    connection=get_db_connection()
    cursor=connection.cursor()

    cursor.execute(
        """
        UPDATE transactions SET amount=%s,category=%s,type=%s,
         description=%s,transaction_date=%s WHERE id=%s
        """,
        (amount,category,type,description,transaction_date,id)
    )
    connection.commit()

    cursor.close()
    connection.close()

    return jsonify({
        "message":"Transaction updated successfully"
    })

@transaction_bp.route("/get_summary")
def get_summary():

    user_id=session.get("user_id")

    connection=get_db_connection()
    cursor=connection.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT 
        SUM(CASE WHEN type='income' THEN AMOUNT ELSE 0 END) AS total_income,
        SUM(CASE WHEN type='expense' THEN AMOUNT ELSE 0 END) AS total_expense
        FROM transactions WHERE user_id=%s
        """,(user_id,)
    )

    summary=cursor.fetchone()

    total_income=summary["total_income"] or 0
    total_expense=summary["total_expense"] or 0

    balance=total_income-total_expense

    cursor.close()
    connection.close()

    return jsonify({
        "total_income":float(total_income),
        "total_expense":float(total_expense),
        "balance":float(balance)
    })

