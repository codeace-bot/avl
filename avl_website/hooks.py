app_name = "avl_website"
app_title = "AVL Website"
app_publisher = "CodeAce IT Solutions"
app_description = "Ashoka AVL Solutions marketing website served as the Frappe website home page"
app_email = "developers@codeace.com"
app_license = "mit"
app_version = "0.0.1"

# ------------------------------------------------------------------------------
# Website home page
# ------------------------------------------------------------------------------
# The static landing page lives at  www/home.html  -> route "/home".
# Pointing `home_page` at that existing route makes "/" serve it.
#
# NOTE: a value set in  Website Settings > Home Page  takes precedence over this
# hook. If "/" does not show this page after install, open Website Settings and
# either clear the Home Page field or set it to `home`, then run
# `bench --site <your-site> clear-cache`.
home_page = "home"

# Static assets shipped in  public/avl/  are served from
#   /assets/avl_website/avl/...
# (referenced with absolute paths inside www/home.html).
