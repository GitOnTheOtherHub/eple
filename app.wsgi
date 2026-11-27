import sys
import site
import os

site.addsitedir('/var/www/eple/env/lib/python3.13/site-packages')

sys.path.insert(0, '/var/www/eple')

os.chdir('/var/www/eple')

os.environ['VIRTUAL_ENV'] = '/var/www/eple/env'
os.environ['PATH'] = '/var/www/eple/env/bin:' + os.environ['PATH']

from app import app as application
