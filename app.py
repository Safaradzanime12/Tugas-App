from flask import Flask, render_template, request, redirect, url_for
from backend.db import get_connection
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# folder upload
UPLOAD_FOLDER = "backend/static/foto_anggrek"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def index():
    return redirect(url_for("tambah_anggrek"))

@app.route("/tambah", methods=["GET", "POST"])
def tambah_anggrek():
    if request.method == "POST":
        nama = request.form["nama_anggrek"]
        jenis = request.form["jenis"]
        interval = request.form["interval_siram"]
        terakhir = request.form["terakhir_siram"]

        foto = request.files["foto"]
        nama_foto = secure_filename(foto.filename)

        # simpan foto
        if nama_foto != "":
            foto.save(os.path.join(app.config["UPLOAD_FOLDER"], nama_foto))

        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO anggrek (nama_anggrek, jenis, interval_siram, terakhir_siram, foto)
        VALUES (%s, %s, %s, %s, %s)
        """
        data = (nama, jenis, interval, terakhir, nama_foto)

        cursor.execute(sql, data)
        conn.commit()

        cursor.close()
        conn.close()

        return "<h2 style='color:green'>Data anggrek berhasil ditambahkan ✅</h2><a href='/tambah'>Tambah Lagi</a>"

    return render_template("tambah_anggrek.html")

if __name__ == "__main__":
    app.run(debug=True)
