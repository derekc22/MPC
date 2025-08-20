import sympy
from sympy import symbols, Matrix, eye, zeros, pprint, sin, cos

# Scalars
phi, theta, psi = symbols("phi theta psi")

Axx = Matrix([ [1, 0, 0], [0, cos(phi), -sin(phi)], [0, sin(phi), cos(phi)] ])
Ayy = Matrix([ [cos(theta), 0, sin(theta)], [0, 1, 0], [-sin(theta), 0, cos(theta)]  ])
Azz = Matrix([ [cos(psi), -sin(psi), 0], [sin(psi), cos(psi), 0], [0, 0, 1] ])




thetadot, phidot, psidot = symbols("thetadot phidot psidot")

"""XYZ (as presented in the YouTube example, sadly)"""
# bypp = Axx * Matrix([0, 1, 0])
# pprint(bypp)

# bzp = (Axx*Ayy) * Matrix([0, 0, 1]) 
# pprint(bzp)

# omega_BN = phidot*Matrix([1, 0, 0]) + thetadot*bypp + psidot*bzp

# pprint(omega_BN)

# A = Matrix([ [1, 0, sin(theta)], [0, cos(phi), -sin(phi)*cos(theta)], [0, sin(phi), cos(phi)*cos(theta)] ])
# x = Matrix([phidot, thetadot, psidot])
# # pprint(A*x)

# Ainv = A.inv()
# pprint(Ainv)

# Rx = Ainv.subs({sin(theta): 0, cos(theta): 1, sin(psi): 0, cos(psi): 1})
# pprint(Rx)




# """ZYX (as presented in the MPC paper)""" 
bypp = Azz * Matrix([0, 1, 0])
pprint(bypp)

bxp = (Azz*Ayy) * Matrix([1, 0, 0]) 
pprint(bxp)

omega_BN = psidot*Matrix([0, 0, 1]) + thetadot*bypp + phidot*bxp

pprint(omega_BN)

A = Matrix([ [cos(psi)*cos(theta), -sin(psi), 0], [sin(psi)*cos(theta), cos(psi), 0], [-sin(theta), 0, 1] ])
x = Matrix([phidot, thetadot, psidot])
pprint(A*x)

Ainv = A.inv()
pprint(Ainv)

Rz = Ainv.subs({sin(theta): 0, cos(theta): 1, sin(phi): 0, cos(phi): 1})
pprint(Rz)


