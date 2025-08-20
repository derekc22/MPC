from sympy import symbols, Matrix, eye, zeros, pprint, sin, cos

# Scalars
F1x, F1y, F1z, F2x, F2y, F2z, M1y, M1z, M2y, M2z = symbols('F1x F1y F1z F2x F2y F2z M1y M1z M2y M2z') # 3D Cartesian contact forces
p1xc, p1yc, p1zc = symbols('p1xc p1yc p1zc') 
p2xc, p2yc, p2zc = symbols('p2xc p2yc p2zc')


# 3 contact forces, 2 moments per foot
u = Matrix([F1x, F1y, F1z, F2x, F2y, F2z, M1y, M1z, M2y, M2z]) # Control input vector, 10 x 1


p1pc = Matrix([p1xc, p1yc, p1zc]) # Cartesian 3D vector from biped foot_i to COM, 3 x 1
p2pc = Matrix([p2xc, p2yc, p2zc])


# In general, a Moment vector is defined as: r x F. Thus, Moment about COM due to contact forces at each foot_i is defined as: pipc x Fi
# The skew-symmetric matrix representation of pipc allows more efficient cross product computation: pipc_skew * Fi
p1pc_skew = p1pc.hat() # Skew-symmetric representation of pipc, 3 x 3
p2pc_skew = p2pc.hat() 


# Selects only the prebuilt moments Miy and Miz, since the prebuilt moment Mix is disregarded
L = Matrix([[0, 0], [1, 0], [0, 1]]) 


# D1 selects the appropriate force components from u such that the RHS includes a Force vector Fnet = [Fxnet, Fynet, Fznet]
# D2 selects the appropriate moment components from u such that the RHS includes a Moment vector Mnet = [Mxnet, Mynet, Mznet]
# Note that "Moment vector" as referred to here is the 3D cartesian vector about which the net moment acting on the robot COM is oriented
D1 = Matrix.hstack(eye(3), eye(3), zeros(3, 2), zeros(3, 2)) # Force selection matrix, 3 x 10
D2 = Matrix.hstack(p1pc_skew, p2pc_skew, L, L) # Moment selection matrix, 3 x 10


D = Matrix.vstack(D1, D2) # Selection matrix, 6 x 10


"""
Same moment balance that is achieved above can also be achieved without the use of skew-symmetric matricies
M1com = p1pc.cross(Matrix([F1x, F1y, F1z]) ) + Matrix([0, M1y, M1z])
M2com = p2pc.cross(Matrix([F2x, F2y, F2z]) ) + Matrix([0, M2y, M2z])
pprint(M1com + M2com)
"""


# angles
# phi = roll, theta = pitch, psi = yaw
psi, omegax, omegay, omegaz = symbols("psi", "omegax", "omegay", "omegaz") 

Rz = Matrix([ [cos(psi), sin(psi), 0], [-sin(psi), cos(psi), 0], [sin(psi), 0, 1] ]) # Linearized rotation matrix, 3 x 3
omega = Matrix([omegax, omegay, omegaz]) # COM angular velocity vector, 3 x 1




