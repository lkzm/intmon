from __future__ import absolute_import, unicode_literals

from celery import shared_task

import object.models as models

@shared_task
def create_new_proj (new):
    newe = []
    breakpoint()
    for x in new:

        sy = models.System.objects.get(pk = context['sys_id'])
        n = x['name']
        i = x['int_id']
        u = sy.proj_base+str(i)
        s = x['status']
        P = models.Project.objects.create(
            syst_id= sy.pk,
            name= n,
            int_id= i,
            url= u,
            status=s,
        )
        newe.append(P)
    return newe
