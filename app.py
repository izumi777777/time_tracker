from flask import Flask, render_template

# Flaskアプリケーションのインスタンスを作成
app = Flask(__name__)

# ルートURL ('/') にアクセスがあった場合に 'index.html' を表示する
@app.route('/')
def index():
    """
    メインページを表示します。
    'templates' フォルダ内の 'index.html' をレンダリングします。
    """
    return render_template('index.html')

# スクリプトが直接実行された場合にサーバーを起動する
if __name__ == '__main__':
    # デバッグモードを有効にしてサーバーを実行
    # 本番環境では debug=False にしてください
    app.run(debug=True)
