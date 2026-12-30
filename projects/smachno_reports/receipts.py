"""Issue copies of an existing receipt. No access to checkout or its ledger."""


def receipt_text(sale):
    return f"№{sale.order_id} · {sale.amount} UAH"


def issue_copy(sale, send_text):
    send_text(receipt_text(sale))


def utf8_output(write_bytes):
    def send_text(text):
        write_bytes(text.encode("utf-8"))

    return send_text
