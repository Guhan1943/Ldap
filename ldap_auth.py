from ldap3 import Server, Connection, ALL
import config


def authenticate_user(username, password):
    user_dn = f"uid={username},{config.BASE_DN}"

    try:
        server = Server(config.LDAP_SERVER, port=config.PORT, get_info=ALL)

        conn = Connection(
            server,
            user=user_dn,
            password=password,
            auto_bind=True
        )

        if conn.bound:
            conn.unbind()
            return True
    except Exception as e:
        print("Auth Error:", e)

    return False


def list_users():
    try:
        server = Server(config.LDAP_SERVER, port=config.PORT, get_info=ALL)

        conn = Connection(
            server,
            user=config.BIND_DN,
            password=config.BIND_PASSWORD,
            auto_bind=True
        )

        conn.search(
            search_base=config.BASE_DN,
            search_filter="(objectClass=person)",
            attributes=["uid", "cn", "mail"]
        )

        users = []
        for entry in conn.entries:
            users.append(str(entry))

        conn.unbind()
        return users

    except Exception as e:
        print("Search Error:", e)
        return []