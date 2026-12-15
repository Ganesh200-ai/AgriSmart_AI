import pymysql

# Pure-Python MySQL driver: avoids compiling mysqlclient (needs system libs) on Railway.
pymysql.version_info = (2, 2, 1, "final", 0)
pymysql.install_as_MySQLdb()
