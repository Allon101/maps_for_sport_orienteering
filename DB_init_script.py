import sqlite3

db_path = 'maps_for_orientiring.db'

with sqlite3.connect(db_path) as conn:
    cursor = conn.cursor
        
    cursor.execute("""CREATE TABLE "chain" (
        "id"	integer,
        "map_id"	INTEGER,
        PRIMARY KEY("id"),
        FOREIGN KEY("map_id") REFERENCES "map"("id")
    );""")
    cursor.execute("""CREATE TABLE "map" (
        "id"	INTEGER,
        "link"	TEXT,
        "scale"	decimal,
        PRIMARY KEY("id")
        );""")
    cursor.execute("""CREATE TABLE "object" (
        "id"	INTEGER,
        "sequence_number"	INTEGER,
        "last_object"	boolean,
        "chain_id"	INTEGER,
        PRIMARY KEY("id"),
        FOREIGN KEY("chain_id") REFERENCES "chain"("id")
    );""")
    cursor.execute("""CREATE TABLE "object_on" (
        "id"	INTEGER,
        "vegetation"	boolean,
        "relief"	boolean,
        "hydrography"	boolean,
        "roads"	boolean,
        "stones"	boolean,
        "artificial_objects"	boolean,
        PRIMARY KEY("id")
    );""")
    cursor.execute("""CREATE TABLE "point" (
        "id"	INTEGER,
        "size"	smallint,
        "place"	decimal,
        PRIMARY KEY("id")
    );""")