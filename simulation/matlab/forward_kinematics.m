function T = forward_kinematics(theta, d, a, alpha)
% FORWARD_KINEMATICS Computes end-effector transformation matrix from DH parameters
% theta: joint angles (rad)
% d: link offsets
% a: link lengths
% alpha: link twists (rad)

n = length(theta);
T = eye(4);

for i = 1:n
    ct = cos(theta(i));
    st = sin(theta(i));
    ca = cos(alpha(i));
    sa = sin(alpha(i));
    
    A_i = [ct, -st*ca,  st*sa, a(i)*ct;
           st,  ct*ca, -ct*sa, a(i)*st;
           0,   sa,     ca,    d(i);
           0,   0,      0,     1];
    T = T * A_i;
end
end
