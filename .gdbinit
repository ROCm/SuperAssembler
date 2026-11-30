# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

python
import sys
print('importing........')
sys.path.insert(0, '/usr/share/gcc/python')
print('imported........')

from libstdcxx.v6.printers import register_libstdcxx_printers
from libstdcxx.v6.xmethods import register_libstdcxx_xmethods
register_libstdcxx_printers(None)
register_libstdcxx_xmethods(gdb.current_objfile())

end

set print pretty on