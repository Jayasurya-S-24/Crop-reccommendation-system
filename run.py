from app import create_app


app = create_app()


if __name__ == "__main__":

    print("=" * 60)
    print("AUTOMATIC CROP RECOMMENDATION SYSTEM")
    print("=" * 60)

    print("Starting Flask backend...")
    print("Local URL : http://127.0.0.1:5000")
    print("Health URL: http://127.0.0.1:5000/health")
    print("=" * 60)

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )